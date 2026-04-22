#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号文章发布工具
支持发布图文消息到微信公众号
"""

import os
import json
import requests
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, List


class WeChatPublisher:
    """微信公众号发布器"""

    def __init__(self, appid: str, secret: str):
        """
        初始化发布器

        Args:
            appid: 微信公众号 AppID
            secret: 微信公众号 AppSecret
        """
        self.appid = appid
        self.secret = secret
        self.access_token = None
        self.token_expire_time = None
        self.base_url = "https://api.weixin.qq.com/cgi-bin"

    def get_access_token(self, force_refresh: bool = False) -> str:
        """
        获取 access_token

        Args:
            force_refresh: 是否强制刷新 token

        Returns:
            access_token
        """
        # 如果 token 还没过期且不强制刷新，直接返回
        if not force_refresh and self.access_token and self.token_expire_time:
            if datetime.now() < self.token_expire_time:
                return self.access_token

        url = f"{self.base_url}/token"
        params = {
            "grant_type": "client_credential",
            "appid": self.appid,
            "secret": self.secret
        }

        response = requests.get(url, params=params)
        result = response.json()

        if "access_token" not in result:
            raise Exception(f"获取 access_token 失败: {result}")

        self.access_token = result["access_token"]
        # 设置过期时间为 7000 秒后（官方是 7200 秒，提前一点刷新）
        self.token_expire_time = datetime.now() + timedelta(seconds=7000)

        return self.access_token

    def upload_image(self, image_path: str, media_type: str = "image") -> str:
        """
        上传图片素材

        Args:
            image_path: 图片文件路径
            media_type: 素材类型，可选 image/thumb

        Returns:
            media_id
        """
        token = self.get_access_token()
        url = f"{self.base_url}/material/add_material"
        params = {
            "access_token": token,
            "type": media_type
        }

        with open(image_path, "rb") as f:
            files = {"media": (os.path.basename(image_path), f, "image/jpeg")}
            response = requests.post(url, params=params, files=files)

        result = response.json()

        if "media_id" not in result:
            raise Exception(f"上传图片失败: {result}")

        return result["media_id"]

    def create_draft(
        self,
        title: str,
        content: str,
        author: str = "",
        digest: str = "",
        thumb_media_id: str = "",
        show_cover_pic: int = 1,
        need_open_comment: int = 0,
        only_fans_can_comment: int = 0
    ) -> str:
        """
        创建草稿

        Args:
            title: 文章标题
            content: 文章内容（HTML 格式）
            author: 作者
            digest: 摘要
            thumb_media_id: 封面图片的 media_id
            show_cover_pic: 是否显示封面，0 为不显示，1 为显示
            need_open_comment: 是否打开评论，0 不打开，1 打开
            only_fans_can_comment: 是否粉丝才可评论，0 所有人可评论，1 粉丝才可评论

        Returns:
            media_id (草稿的 ID)
        """
        token = self.get_access_token()
        url = f"{self.base_url}/draft/add"
        params = {"access_token": token}

        articles = [{
            "title": title,
            "author": author,
            "digest": digest,
            "content": content,
            "content_source_url": "",
            "thumb_media_id": thumb_media_id,
            "show_cover_pic": show_cover_pic,
            "need_open_comment": need_open_comment,
            "only_fans_can_comment": only_fans_can_comment
        }]

        data = {"articles": articles}
        response = requests.post(url, params=params, json=data)
        result = response.json()

        if "media_id" not in result:
            raise Exception(f"创建草稿失败: {result}")

        return result["media_id"]

    def publish_article(self, media_id: str) -> Dict:
        """
        发布文章（将草稿发布）

        Args:
            media_id: 草稿的 media_id

        Returns:
            发布结果
        """
        token = self.get_access_token()
        url = f"{self.base_url}/freepublish/submit"
        params = {"access_token": token}
        data = {"media_id": media_id}

        response = requests.post(url, params=params, json=data)
        result = response.json()

        if result.get("errcode", 0) != 0:
            raise Exception(f"发布文章失败: {result}")

        return result

    def mass_send_article(self, media_id: str, send_ignore_reprint: int = 0) -> Dict:
        """
        群发文章（将草稿群发给所有用户）

        Args:
            media_id: 草稿的 media_id
            send_ignore_reprint: 是否忽略转载检测，0为检测，1为忽略

        Returns:
            群发结果
        """
        token = self.get_access_token()
        url = f"{self.base_url}/message/mass/sendall"
        params = {"access_token": token}
        data = {
            "filter": {
                "is_to_all": True  # 发送给所有用户
            },
            "mpnews": {
                "media_id": media_id
            },
            "msgtype": "mpnews",
            "send_ignore_reprint": send_ignore_reprint
        }

        response = requests.post(url, params=params, json=data)
        result = response.json()

        if result.get("errcode", 0) != 0:
            raise Exception(f"群发文章失败: {result}")

        return result

    def create_default_cover(self, title: str, output_path: str = "/tmp/wechat_default_cover.jpg") -> str:
        """
        创建默认封面图片

        Args:
            title: 文章标题
            output_path: 输出路径

        Returns:
            封面图片路径
        """
        try:
            from PIL import Image, ImageDraw, ImageFont

            width, height = 900, 500
            img = Image.new('RGB', (width, height), color='#f0f0f0')
            draw = ImageDraw.Draw(img)

            # 绘制简单背景
            draw.rectangle([(0, 0), (width, height)], fill='#f5f5f5')

            # 保存图片
            img.save(output_path, 'JPEG', quality=85)
            return output_path
        except Exception as e:
            print(f"创建默认封面失败: {e}")
            return None

    def publish_article_directly(
        self,
        title: str,
        content: str,
        author: str = "",
        digest: str = "",
        cover_image: Optional[str] = None,
        show_cover_pic: int = 1,
        need_open_comment: int = 0,
        only_fans_can_comment: int = 0,
        use_mass_send: bool = False,
        send_ignore_reprint: int = 0,
        auto_create_cover: bool = True
    ) -> Dict:
        """
        直接发布文章（创建草稿 + 发布/群发）

        Args:
            title: 文章标题
            content: 文章内容（HTML 格式）
            author: 作者
            digest: 摘要
            cover_image: 封面图片路径（如果不提供且auto_create_cover=True，会自动生成）
            show_cover_pic: 是否显示封面
            need_open_comment: 是否打开评论
            only_fans_can_comment: 是否粉丝才可评论
            use_mass_send: 是否使用群发接口（True=群发，False=发布）
            send_ignore_reprint: 群发时是否忽略转载检测
            auto_create_cover: 如果没有封面图片，是否自动创建默认封面

        Returns:
            发布结果
        """
        # 上传封面图片
        thumb_media_id = ""
        temp_cover_created = False

        if cover_image and os.path.exists(cover_image):
            print(f"正在上传封面图片: {cover_image}")
            thumb_media_id = self.upload_image(cover_image, media_type="thumb")
            print(f"封面图片上传成功，media_id: {thumb_media_id}")
        elif auto_create_cover:
            # 自动创建默认封面
            print("未提供封面图片，正在创建默认封面...")
            default_cover = self.create_default_cover(title)
            if default_cover:
                thumb_media_id = self.upload_image(default_cover, media_type="thumb")
                print(f"默认封面上传成功，media_id: {thumb_media_id}")
                temp_cover_created = True
            else:
                raise Exception("需要封面图片，但自动创建失败。请提供 --cover 参数或安装 Pillow 库")

        # 创建草稿
        print("正在创建草稿...")
        media_id = self.create_draft(
            title=title,
            content=content,
            author=author,
            digest=digest,
            thumb_media_id=thumb_media_id,
            show_cover_pic=show_cover_pic,
            need_open_comment=need_open_comment,
            only_fans_can_comment=only_fans_can_comment
        )
        print(f"草稿创建成功，media_id: {media_id}")

        # 发布或群发文章
        if use_mass_send:
            print("正在群发文章...")
            result = self.mass_send_article(media_id, send_ignore_reprint)
            print("文章群发成功！")
        else:
            print("正在发布文章...")
            result = self.publish_article(media_id)
            print("文章发布成功！")

        return result


def load_config(config_path: str = "wechat_config.json") -> Dict:
    """加载配置文件"""
    # 如果路径是默认值，尝试查找配置文件
    if config_path == "wechat_config.json":
        # 尝试多个位置
        possible_paths = [
            "wechat_config.json",  # 当前目录
            "config/wechat_config.json",  # config 目录
            "../config/wechat_config.json",  # 上一级的 config 目录
            os.path.join(os.path.dirname(__file__), "../config/wechat_config.json"),  # 相对于脚本的位置
        ]
        for path in possible_paths:
            if os.path.exists(path):
                config_path = path
                break

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"配置文件不存在: {config_path}\n"
            f"请在以下位置之一创建配置文件或使用 --appid 和 --secret 参数:\n"
            f"  - wechat_config.json\n"
            f"  - config/wechat_config.json"
        )

    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def read_content_file(file_path: str) -> str:
    """读取内容文件"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="微信公众号文章发布工具")

    # 认证参数
    parser.add_argument("--appid", help="微信公众号 AppID")
    parser.add_argument("--secret", help="微信公众号 AppSecret")
    parser.add_argument("--config", default="wechat_config.json", help="配置文件路径")

    # 文章参数
    parser.add_argument("--title", required=True, help="文章标题")
    parser.add_argument("--content", help="文章内容（HTML 格式）")
    parser.add_argument("--content-file", help="文章内容文件路径（HTML 格式）")
    parser.add_argument("--author", default="", help="作者")
    parser.add_argument("--digest", default="", help="摘要")
    parser.add_argument("--cover", help="封面图片路径")
    parser.add_argument("--show-cover", type=int, default=1, choices=[0, 1],
                       help="是否显示封面，0 为不显示，1 为显示")
    parser.add_argument("--open-comment", type=int, default=0, choices=[0, 1],
                       help="是否打开评论，0 不打开，1 打开")
    parser.add_argument("--fans-only-comment", type=int, default=0, choices=[0, 1],
                       help="是否粉丝才可评论，0 所有人可评论，1 粉丝才可评论")

    # 发布方式参数
    parser.add_argument("--mass-send", action="store_true",
                       help="使用群发接口发布（默认使用发布接口）")
    parser.add_argument("--ignore-reprint", type=int, default=0, choices=[0, 1],
                       help="群发时是否忽略转载检测，0 为检测，1 为忽略")
    parser.add_argument("--no-auto-cover", action="store_true",
                       help="禁用自动创建封面功能（如果未提供封面将报错）")

    args = parser.parse_args()

    # 获取认证信息
    if args.appid and args.secret:
        appid = args.appid
        secret = args.secret
    else:
        config = load_config(args.config)
        appid = config.get("appid")
        secret = config.get("secret")

        if not appid or not secret:
            raise ValueError("必须提供 appid 和 secret")

    # 获取文章内容
    if args.content:
        content = args.content
    elif args.content_file:
        content = read_content_file(args.content_file)
    else:
        raise ValueError("必须提供 --content 或 --content-file 参数")

    # 创建发布器并发布文章
    publisher = WeChatPublisher(appid, secret)

    try:
        result = publisher.publish_article_directly(
            title=args.title,
            content=content,
            author=args.author,
            digest=args.digest,
            cover_image=args.cover,
            show_cover_pic=args.show_cover,
            need_open_comment=args.open_comment,
            only_fans_can_comment=args.fans_only_comment,
            use_mass_send=args.mass_send,
            send_ignore_reprint=args.ignore_reprint,
            auto_create_cover=not args.no_auto_cover
        )

        print("\n" + "="*50)
        if args.mass_send:
            print("群发成功！")
        else:
            print("发布成功！")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        print("="*50)

    except Exception as e:
        print(f"\n错误: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
