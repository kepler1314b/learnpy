# -*-coding:utf-8 -*-


from selenium import webdriver
import time         
# options = webdriver.ChromeOptions()
# options.add_argument('headless')
browser = webdriver.Chrome()
browser.maximize_window()
browser.get('http://www.baidu.com')
time.sleep(5)
try:
    browser.refresh()
    print("刷新成功")
except:
    print('失败')
