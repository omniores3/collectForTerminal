from telethon.sync import TelegramClient
from telethon import events
import re
import asyncio
import time
from collections import deque
import requests
import random
# from telethon.tl.custom import KeyboardButtonCallback

api_id = 
api_hash = ''
phone_number = 

api_host = 'https://'

client = TelegramClient('session_name', api_id, api_hash)


key_worlds = [ '新闻', 'telegram','社区', '闲聊', '同城', '应用' , '二次元', '动漫', '金融', '狗推', '娱乐', '爱情', '科学上网', '飞机', '科学上网', 'telegram','AI', '股民', 'FB', '交流群', '狗推',"股民","投资", "购物", "数据", "加密货币", "股票", "交友", "出海", "视频", "裸聊", "一对一", "1v1", "动画", "vpn", "机场", "wise", "u卡", "c2c", "运维", "服务器", "麻辣烫","大事件", "新闻", "水果", "果园","索引", "招聘", "快递", '探花', '修车', '美女', '嫖娼', 'av', '偷拍', '扫街', '菲律宾', '麻豆', '缅甸', '越南', '迪拜', '马尼拉', 'pasay', '中国', '二手', '支付', '包网', '大楼', 'group', 'java', '开发', 'go', 'python', '工作', 'job', 'work', '搜索', 'pay', '代付', 'IM', '即时通讯', '聊天', '软件', '体育', 'nodejs', '前端', '后端', 'Youtube', '互粉', '刷量', '粉丝', '外围', '楼凤', "北京", "上海", "广州", "深圳", "天津", "重庆", "成都", "杭州", "南京", "武汉", "西安", "郑州", "长沙", "青岛", "沈阳", "大连", "宁波", "厦门", "福州", "济南", "无锡", "徐州", "常州", "苏州", "南通", "连云港", "淮安", "盐城", "扬州", "镇江", "泰州", "宿迁", "约炮","探探", "陌陌", "跨境", "电商", "直播", "微信", "支付宝", "qq", "小红书", "西港", "币安", "Binance", "Coinbase Pro", "Kraken", "Bitstamp", "Huobi", "OKEx", "Bittrex", "Gemini", "KuCoin", "Bitfinex", "Upbit", "Binance.US", "FTX", "Deribit", "Bybit", "Gate.io", "Bithumb", "BitFlyer", "OKCoin", "Liquid", "BTC", "ETH", "BNB", "ADA", "SOL", "XRP", "DOT", "DOGE", "AVAX", "LINK", "LTC", "XLM", "BCH", "UNI", "ATOM", "XTZ", "MATIC", "VET", "THETA", "FIL", "内射", "三级片", "91", "草榴", "天美", "传媒", "sex", "无码", "东京热", "韩国", "乱伦", "母子", "强奸", "素人", "老少欢", "颜射", "吞精", "女同", "男同", "爆菊", "后庭", "大屌", "群交", "野战", "师生", "母子", "父女", "车震", "菠菜", "博彩", "赌场", "赌博", "交易", "二手车", "汽车", "外卖", "宠物", "猫", "狗", "菲妹", "越南妹", "开房", "汽车", "globe", "smart", "globe", "gomo", "makati", "帕赛", "马尼拉", "iphone", "华为", "三星", "北京炸酱面", "上海小笼包", "四川麻辣火锅", "广东烧腊", "福建闽南小吃", "湖南酸辣粉", "江苏盐水鸭", "陕西沉香劲爆鸡", "云南过桥米线", "台湾小吃", "新疆手抓饭", "粤菜", "川菜", "湘菜", "苏菜", "浙菜", "闽菜", "徽菜", "京菜", "鲁菜", "豫菜", "夜市", "车展", "美甲", "化妆", "美容", "护肤", "时装", "珠宝", "手表", "运动鞋", "街拍", "冲浪", "跑步", "篮球", "足球", "羽毛球", "乒乓球", "高尔夫", "骑行", "马拉松", "游泳", "跳水", "跳绳", "健美", "攀岩", "徒步", "潜水", "滑板", "棒球", "冰球", "射击", "拳击", "跆拳道", "柔道", "武术", "瑜伽", "普拉提", "冥想", "心灵", "打坐", "露营", "极限运动", "登山", "滑雪", "冬奥", "秋季", "夏季", "春季", "冬季", "旅游", "度假", "民宿", "酒店", "餐厅", "咖啡馆", "酒吧", "夜店", "影院", "剧院", "博物馆", "动物园", "游乐园", "儿童乐园", "水族馆", "历史遗址", "风景", "海滩", "岛屿", "公园", "广场", "花园", "森林", "温泉", "瀑布", "河流", "湖泊", "山脉", "沙漠", "草原", "峡谷", "火山", "冰川", "珊瑚礁", "大坝", "桥梁", "道路", "隧道", "建筑设计", "室内设计", "艺术品", "创意", "摄影作品", "壁纸", "插画", "CG艺术", "数字艺术", "油画", "水彩", "素描", "雕刻", "艺术家", "手工艺", "陶器", "玻璃艺术", "纺织品", "织物", "小说", "漫画", "雕塑", "动画", "编舞", "剧本", "民俗", "古董", "收藏", "天文", "地理", "气象", "考古", "人类学", "生态", "地球", "数学", "化学", "物理", "工程", "机器人", "编织", "刺绣", "陶艺", "书法", "篆刻", "香道", "风水", "星座", "塔罗", "占星", "心理测试", "人物传记", "品牌", "广告", "营销", "消费", "理财", "保险", "房产", "装修", "家居", "二手市场", "城市规划", "交通", "公共艺术", "艺术展", "舞台剧", "广播", "配音", "配乐", "教育", "创业", "编程", "设计", "心理学", "投资", "人工智能", "区块链", "宇宙", "生物", "环保", "绘画", "文学", "哲学", "音乐剧", "冒险", "健身", "瑜伽", "冥想", "咖啡", "茶道", "园艺", "手工", "烘焙", "宠物", "摄影器材", "无人机", "自驾游", "攀岩", "滑雪", "潜水", "露营", "模型", "棋类", "魔术", "短视频", "直播", "语言学习", "翻译", "社交媒体", "旅行", "音乐", "美食", "科技", "电影", "摄影", "运动", "自然", "时尚", "建筑", "历史", "文化", "阅读", "游戏", "健康", "海外"]
#key_worlds = ["西班牙", "瑞典", "希腊", "波兰", "丹麦", "芬兰", "阿尔及利亚", "乌克兰", "越南", "菲律宾", "克罗地亚", "捷克", "摩洛哥", "罗马尼亚", "哈萨克斯坦", "阿根廷", "瑞士", "埃及", "印度尼西亚", "沙特阿拉伯", "土耳其", "意大利", "阿联酋", "比利时", "韩国", "挪威", "新加坡", "葡萄牙", "泰国", "哥伦比亚", "中国", "美国", "日本", "韩国", "英国", "法国", "德国", "俄罗斯", "加拿大", "澳大利亚", "印度", "巴西", "南非", "新西兰", "墨西哥"]
index = 0

# 添加搜索队列
search_queue = deque()
current_searching = False
current_keyword = None
search_complete = False
max_retries = 20  # 最大重试次数
current_page = 1  # 当前页码
max_pages = 50  # 最大页数限制

async def process_search_queue():
    global current_searching, current_keyword, search_complete, current_page
    while search_queue:
        if not current_searching:
            current_searching = True
            search_complete = False
            current_page = 0  # 重置页码
            current_keyword = search_queue.popleft()
            print(f"开始搜索关键词: {current_keyword}")
            await search_to_so1234bot_next_key(current_keyword)
            # 等待搜索结果加载
            await asyncio.sleep(25)
        await asyncio.sleep(25)

@client.on(events.NewMessage)
async def handle_new_message(event):
    global current_searching, search_complete, current_page
    print(f"收到新消息: {event.text[:50]}...")  # 只打印前50个字符
    
    # 保存群组信息
    await send_to_sou_ho(event.text)
    
    # 处理按钮
    if event.reply_markup:
        print(f"检测到按钮，行数: {len(event.reply_markup.rows)}")
        
        # 打印所有按钮信息用于调试
        for row_index, row in enumerate(event.reply_markup.rows):
            for button_index, button in enumerate(row.buttons):
                print(f"按钮位置: 行{row_index+1}, 列{button_index+1}, 文本: {button.text}")
                
                # 处理下一页按钮 - 多种匹配方式
                if any(x in button.text for x in ['下一页', '➡️', 'Next', 'next']):
                    print(f"找到下一页按钮，当前页码: {current_page}")
                    
                    # 检查是否达到最大页数限制
                    if current_page >= max_pages:
                        print(f"达到最大页数限制 ({max_pages})，切换到下一个关键词")
                        search_complete = True
                        current_searching = False
                        await process_search_queue()
                        return
                    
                    retry_count = 0
                    while retry_count < max_retries:
                        try:
                            # 添加延迟，确保消息完全加载
                            await asyncio.sleep(25)
                            # 尝试多种点击方式
                            try:
                                await event.message.click(row_index, button_index)
                            except:
                                try:
                                    await event.click(button)
                                except:
                                    await event.message.click(button)
                            print("已点击下一页按钮")
                            current_page += 1
                            # 添加延迟，等待新页面加载
                            await asyncio.sleep(25)
                            return
                        except Exception as e:
                            print(f"点击下一页按钮时出错 (尝试 {retry_count + 1}/{max_retries}): {e}")
                            retry_count += 1
                            await asyncio.sleep(25)
                    
                    # 如果重试次数用完，可能是达到翻页限制
                    print("达到最大重试次数，可能是翻页限制")
                    search_complete = True
                    current_searching = False
                    await process_search_queue()
                    return
                if button_index+1 != 1:
                    #continue
                    #pass
                # 处理购买广告按钮（最后一页）
                    if any(x in button.text for x in [ 'Buy', 'buy', '广告']):
                        print("检测到最后一页")
                    # 添加延迟，确保操作完成
                        await asyncio.sleep(25)
                        search_complete = True
                        current_searching = False
                    # 处理下一个关键词
                        await process_search_queue()
                        return

        # 检查是否是最后一页（通过行数判断）
        if len(event.reply_markup.rows) < 0:
            print("检测到最后一页（通过行数判断）")
            # 添加延迟，确保操作完成
            await asyncio.sleep(25)
            search_complete = True
            current_searching = False
            # 处理下一个关键词
            await process_search_queue()
            return

    # 如果没有按钮，可能是搜索结果加载中
    else:
        print("没有检测到按钮，等待搜索结果加载...")
        await asyncio.sleep(25)
        return

@client.on(events.MessageEdited)
async def handle_message_edit(event):
    global current_searching, search_complete, current_page
    print(f"收到编辑消息: {event.message.text[:50]}...")  # 只打印前50个字符
    
    await send_to_sou_ho(event.message.text)
    
    if event.reply_markup:
        print(f"检测到编辑消息的按钮，行数: {len(event.reply_markup.rows)}")
        
        # 打印所有按钮信息用于调试
        for row_index, row in enumerate(event.reply_markup.rows):
            for button_index, button in enumerate(row.buttons):
                print(f"按钮位置: 行{row_index+1}, 列{button_index+1}, 文本: {button.text}")
                
                # 处理下一页按钮 - 多种匹配方式
                if any(x in button.text for x in ['下一页', '➡️', 'Next', 'next']):
                    print(f"找到下一页按钮，当前页码: {current_page}")
                    
                    # 检查是否达到最大页数限制
                    if current_page >= max_pages:
                        print(f"达到最大页数限制 ({max_pages})，切换到下一个关键词")
                        search_complete = True
                        current_searching = False
                        await process_search_queue()
                        return
                    
                    retry_count = 0
                    while retry_count < max_retries:
                        try:
                            # 添加延迟，确保消息完全加载
                            await asyncio.sleep(25)
                            # 尝试多种点击方式
                            try:
                                await event.message.click(row_index, button_index)
                            except:
                                try:
                                    await event.click(button)
                                except:
                                    await event.message.click(button)
                            print("已点击下一页按钮")
                            current_page += 1
                            # 添加延迟，等待新页面加载
                            await asyncio.sleep(25)
                            return
                        except Exception as e:
                            print(f"点击下一页按钮时出错 (尝试 {retry_count + 1}/{max_retries}): {e}")
                            retry_count += 1
                            await asyncio.sleep(25)
                    
                    # 如果重试次数用完，可能是达到翻页限制
                    print("达到最大重试次数，可能是翻页限制")
                    search_complete = True
                    current_searching = False
                    await process_search_queue()
                    return
                
                # 处理购买广告按钮（最后一页）
                if any(x in button.text for x in ['Buy', 'buy', '广告']):
                    print("检测到最后一页")
                    # 添加延迟，确保操作完成
                    await asyncio.sleep(25)
                    search_complete = True
                    current_searching = False
                    # 处理下一个关键词
                    await process_search_queue()
                    return

        # 检查是否是最后一页（通过行数判断）
        if len(event.reply_markup.rows) < 0:
            print("检测到最后一页（通过行数判断）")
            # 添加延迟，确保操作完成
            await asyncio.sleep(25)
            search_complete = True
            current_searching = False
            # 处理下一个关键词
            await process_search_queue()
            return

@client.on(events.CallbackQuery)
async def handle_callback_query(event):
    # 检查按钮数据
    button_data = event.data.decode('utf-8')
    
    # 在这里执行你的操作，根据按钮数据判断要做什么
    if button_data == 'your_button_data':
        await event.answer("Button clicked!")


async def send_to_sou_ho(data):
    entity = 'souhobot'
    pattern = r'\[([^\]]+)]\(https://t.me/([^)]+)\) (\d+(?:\.\d+)?)\s?[Kk]'     # @soso 正则
    matches = re.findall(pattern, data)
    print(data)
    print("分割符--------------------------")
    print(matches)
    with open("output.txt", "a", encoding='utf-8') as file:
       for match in matches:
           bracket_content = match[0]   # 方括号里的内容
           url_path = match[1]          # 网址路径部分
           k_value = str(int(float(match[2]) * 1000))            # K/k前面的数字值
           #file.write(link + "\n")
           url = api_host + '/api/groups/insert.html?groupusername=' + url_path
           print(url)
           response = requests.get(url, verify=False)
           print(response)
           print(f'保存群组: {bracket_content}, 链接: {url_path}, 成员数: {k_value}')

async def search_to_so1234bot_next_key(message):
    try:
        entity = 'sosoo'
        await client.send_message(entity, message)
        print(f'发送搜索关键词: {message}')
        # 添加延迟，等待搜索结果
        await asyncio.sleep(10)
    except Exception as e:
        print(f'发送搜索关键词时出错: {e}')
        current_searching = False
        search_complete = True



def search_to_so1234bot(message):
    # 发送消息
    entity = 'sosoo'
    client.send_message(entity, message)


@client.on(events.InlineQuery)
async def handle_inline_query(event):
    print(f"Inline query received: {event.text}")



async def main():
    try:
        # 先连接客户端
        print("正在连接客户端...")
        await client.connect()
        
        # 检查是否已经登录
        if not await client.is_user_authorized():
            print("未登录，开始登录流程...")
            
            # 发送验证码请求
            try:
                await client.send_code_request(phone_number)
                print("验证码已发送到您的手机")
            except Exception as e:
                print(f"发送验证码失败: {e}")
                await client.disconnect()
                return
            
            # 获取验证码
            while True:
                try:
                    code = input('请输入收到的验证码: ')
                    if not code:
                        print("验证码不能为空")
                        continue
                    break
                except KeyboardInterrupt:
                    print("\n程序已终止")
                    await client.disconnect()
                    return
            
            # 尝试登录
            try:
                await client.sign_in(phone_number, code)
                print("登录成功！")
            except Exception as e:
                if "password" in str(e):
                    print("检测到两步验证，请输入密码")
                    try:
                        password = input('请输入两步验证密码: ')
                        if not password:
                            print("密码不能为空")
                            await client.disconnect()
                            return
                        await client.sign_in(password=password)
                        print("登录成功！")
                    except Exception as e:
                        print(f"密码验证失败: {e}")
                        await client.disconnect()
                        return
                else:
                    print(f"登录失败: {e}")
                    if "phone_code_invalid" in str(e):
                        print("验证码错误，请重新运行程序")
                    await client.disconnect()
                    return
        
        # 将关键词添加到搜索队列
        for keyword in key_worlds:
            search_queue.append(keyword)
        
        # 开始处理搜索队列
        print("开始处理搜索队列...")
        await process_search_queue()
        
        # 运行客户端直到断开连接
        await client.run_until_disconnected()
        
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        if client.is_connected():
            await client.disconnect()
            print("客户端已断开连接")

# 运行主函数
if __name__ == '__main__':
    asyncio.run(main())
