#!/usr/bin/env python3
"""
Gemini API 连接测试脚本
用于验证 Gemini API 密钥和连接是否正常
"""

import requests
import json

def test_gemini_api():
    """测试 Gemini API 连接"""
    
    # API 配置
    api_key = "AIzaSyBzYtC_pX_UWU-LQzaKXNNNzGg84nn3Cnk"
    base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"
    
    # 请求头
    headers = {
        "Content-Type": "application/json",
    }
    
    # 请求数据
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": "Hello, this is a test message. Please respond with 'API connection successful!'"
                    }
                ]
            }
        ]
    }
    
    # 构建完整的 URL
    url = f"{base_url}?key={api_key}"
    
    try:
        print("🔄 正在测试 Gemini API 连接...")
        print(f"📡 API URL: {base_url}")
        print(f"🔑 API Key: {api_key[:20]}...")
        print("-" * 50)
        
        # 发送请求
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ API 连接成功！")
            print("📝 响应内容:")
            
            if 'candidates' in result and len(result['candidates']) > 0:
                content = result['candidates'][0]['content']['parts'][0]['text']
                print(f"   {content}")
            else:
                print("   响应格式异常")
                
        else:
            print(f"❌ API 连接失败！")
            print(f"   状态码: {response.status_code}")
            print(f"   错误信息: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ 网络请求错误: {e}")
    except Exception as e:
        print(f"❌ 其他错误: {e}")

if __name__ == "__main__":
    test_gemini_api()