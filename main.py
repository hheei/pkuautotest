import json
import requests
import argparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--username", type=str, required=True)
    parser.add_argument("-p", "--password", type=str, required=True)
    args = parser.parse_args()
    USERNAME = args.username
    PASSWORD = args.password

    QA = {6587: [1], 6588: [0], 6589: [3], 6590: [0], 6591: [0], 6592: [3], 6593: [1], 6594: [1], 6595: [2], 6596: [3], 6597: [1], 6598: [1], 6599: [3], 6600: [0], 6601: [2], 6602: [0, 1, 2, 3], 6603: [0, 3], 6604: [0, 1, 2, 3], 6605: [0, 1, 2], 6606: [0, 1, 2, 3],
        9169: ['2'], 9170: ['记过'], 9171: ['警告'], 9172: ['严重警告'], 9173: ['2周'], 9174: ['2'], 9175: ['30'], 9176: ['1'], 9177: ['警告'], 9178: ['记过'],
        9179: ['180', '保留学籍'], 9180: ['3'], 9181: ['2'], 9182: ['退学'], 9183: ['开除学籍'], 9184: ['开除学籍'], 9185: ['2周'], 9186: ['2'], 9187: ['留校察看'], 9188: ['记过'],
        9189: ['警告'], 9190: ['记过'], 9191: ['记过'], 9192: ['记过'], 9193: ['留校察看'], 9194: ['记过'], 9195: ['留校察看'], 9196: ['记过'], 9197: ['留校察看'], 9198: ['警告'],
        9199: ['记过'], 9200: ['警告'], 9201: ['严重警告'], 9202: ['开除学籍'], 9203: ['警告'], 9204: ['记过'], 9205: ['记过'], 9206: ['留校察看'], 9207: ['三分之一'], 9208: ['严重警告'],
        9209: [1], 9210: [1], 9211: [1], 9212: [1], 9213: [1], 9214: [1], 9215: [1], 9216: [0], 9217: [1], 9218: [0],
        9219: [1], 9220: [1], 9221: [1], 9222: [1], 9223: [1], 9224: [1], 9225: [1], 9226: [0], 9227: [1], 9228: [0],
        9229: [1], 9230: [1], 9231: [1], 9232: [0], 9233: [1], 9234: [1], 9235: [1], 9236: [0], 9237: [0], 9238: [1],
        9239: [1], 9240: [0], 9241: [0], 9242: [1], 9243: [0], 9244: [1], 9245: [1], 9246: [0], 9247: [1], 9248: [1],
        9249: [2], 9250: [3], 9251: [0], 9252: [1], 9253: [2], 9254: [1], 9255: [0], 9256: [0], 9257: [1], 9258: [1],
        9259: [1], 9260: [0], 9261: [0], 9262: [2], 9263: [1], 9264: [2], 9265: [0], 9266: [2], 9267: [0], 9268: [0],
        9269: [0], 9270: [3], 9271: [2], 9272: [3], 9273: [0], 9274: [0], 9275: [2], 9276: [2], 9277: [2], 9278: [1],
        9279: [3], 9280: [1], 9281: [1], 9282: [1], 9283: [2], 9284: [2], 9285: [3], 9286: [3], 9287: [0], 9288: [3],
        9289: [3], 9290: [3], 9291: [1], 9292: [1], 9293: [3], 9294: [2], 9295: [3], 9296: [3], 9297: [0], 9298: [2],
        9299: [3], 9300: [2], 9301: [1], 9302: [3], 9303: [1], 9304: [1], 9305: [0], 9306: [0], 9307: [1], 9308: [1],
        9309: [0, 1, 2, 3], 9310: [1, 3], 9311: [0, 1, 2, 3], 9312: [0, 1, 2, 3], 9313: [0, 1, 2, 3], 9314: [0, 1, 2, 3], 9315: [0, 1, 2, 3], 9316: [0, 1, 2, 3], 9317: [1, 2, 3], 9318: [0, 1],
        9319: [0, 1], 9320: [0, 1, 2, 3], 9321: [0, 2, 3], 9322: [0, 1, 2, 3], 9323: [0, 1, 3], 9324: [0, 2, 3], 9325: [0, 1, 2, 3], 9326: [0, 1, 2, 3], 9327: [0, 2, 3], 9328: [0, 1, 2],
        9329: [0, 1, 2], 9330: [0, 2, 3], 9331: [0, 1, 2, 3], 9332: [0, 1, 2, 3], 9333: [0, 1, 2, 3], 9334: [0, 1, 2, 3], 9335: [0, 1, 2, 3], 9336: [0, 1, 2, 3], 9337: [0, 1, 2, 3], 9338: [0, 1, 2, 3]
        }

    driver = webdriver.Chrome()
    driver.get("https://test.pku.edu.cn/")
    wait = WebDriverWait(driver, 10)
    username_field = wait.until(
        EC.presence_of_element_located((By.ID, "user_name")))
    username_field.clear()
    username_field.send_keys(USERNAME)
    password_field = wait.until(
        EC.presence_of_element_located((By.ID, "password")))
    password_field.clear()
    password_field.send_keys(PASSWORD)
    login_button = wait.until(EC.element_to_be_clickable((By.ID, "logon_button")))
    login_button.click()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.m_news_list")))

    cookies = driver.get_cookies()
    session = requests.Session()

    for cookie in cookies:
        session.cookies.set(cookie['name'], cookie['value'])

    for form in [152, 178]:
        print(f"Start to process {form}...")
        re = session.post(f"https://test.pku.edu.cn/answer/delete?aid={form}")
        time.sleep(1)
        re = session.get(f"https://test.pku.edu.cn/answer/detail?aid={form}")
        questions = json.loads(re.text)['data']['questions']
        answers = {}
        for question in questions:
            qid, qtype = question['id'], question['type']
            if qtype == 'radio':
                selected_option = question['options'][QA[qid][0]]['content']
                answers[f'answer[{qid}]'] = selected_option

            elif qtype == 'checkbox':
                for opt in QA[qid]:
                    option_id = question['options'][opt]['id']
                    answers[f'answer[{qid}][{option_id}]'] = question['options'][opt]['content']

            elif qtype == 'completion':
                for i, opt in enumerate(question['options']):
                    answers[f'answer[{qid}][{opt["id"]}]'] = QA[qid][i]

            elif qtype == 'choose':
                answers[f'answer[{qid}]'] = 'yes' if QA[qid][0] else 'no'

        post_url = f"https://test.pku.edu.cn/answer/post?aid={form}&file="
        post_response = session.post(post_url, data=answers)
        print(f"Submit answer response: {post_response.text}")

if __name__ == "__main__":
    main()