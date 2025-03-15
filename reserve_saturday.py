import sys
import time
import argparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# chrome_options = webdriver.ChromeOptions()
# chrome_options.add_argument("--incognito")

def set_chrome_driver():
    chrome_options = webdriver.ChromeOptions()
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)


def login():
    # 로그인 하기
    login_id = driver.find_element(By.CSS_SELECTOR, "#login_id")
    login_pwd = driver.find_element(By.CSS_SELECTOR, "#login_passwd")
    login_id.send_keys('tjdwhd3345')
    login_pwd.send_keys('rmflsdnpdl911')
    login_btn = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.login()"]')
    login_btn.click()


def close_notice():
    # notice 닫기
    try:
        not_anymore_today_check = driver.find_elements(By.CSS_SELECTOR, ".notice .layer .checker ~ label")
        not_anymore_today_check.reverse()
        notice_buttons = driver.find_elements(By.CSS_SELECTOR, ".notice .layer button")
        notice_buttons.reverse()
        for idx, btn in enumerate(notice_buttons):
            not_anymore_today_check[idx].click()
            btn.click()
    except Exception as e:
        print('close_notice 예외 발생', e)


def next_month():
    time.sleep(1)
    next_month_button = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.goNextMonth()"]')
    next_month_button.click()
    time.sleep(1)


def select_day(count=0, date_arr=None):
    # 선택할 때 까지 무한 반복
    if date_arr is None:
        date_arr = []
    is_choose = False
    try:
        while not is_choose:
            # for i in range(1000):
            #   if (i+1) % 3 == 0:
            #     driver.refresh()
            #     close_notice()
            # choose_camp_type(2)
            if (count + 1) % 5 == 0:
                driver.refresh()
                close_notice()

                next_month()

            if is_choose: break
            count = count + 1
            print("count: ", count)
            for idx in date_arr:
                # 왼쪽 날짜 선택
                day = WebDriverWait(driver, 1).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, '#calendarTable tbody td'))
                )
                day[idx].click()
                """ # 날짜 선택에 따른 캠핑사이트 목록
                camp_sites = WebDriverWait(driver, 1).until(
                  EC.visibility_of_all_elements_located((By.CSS_SELECTOR, '.product_box'))
                )
                # 자가텐트 필요한 이팝나무 제외
                camp_sites = camp_sites[10:]
                
                # 선택가능한 캠핑사이트 있는지 확인
                for camp_site in camp_sites:
                  camp_class = camp_site.get_attribute('class')
                  if camp_class == "product_box normal":
                  # if camp_class == "product_box saled":
                    selected_day = WebDriverWait(driver, 1).until(
                      EC.presence_of_element_located((By.CSS_SELECTOR, '.select_day a'))
                    )
                    print("############# 찾았다!!!!!", time.strftime('%Y-%m-%d %H:%M:%S'))
                    selected_site = camp_site.get_attribute('alt')[:5]
                    print('@@@@@@@@@@@@@@@@@ [ 선택된 날짜:', selected_day.text, '선택된 곳:', selected_site, ' ] @@@@@@@@@@@@@@@@@')
                    driver.maximize_window()
                    camp_site.click()
                    isChoose = True
                    break
                """
                camp_sites: list = []
                try:
                    camp_sites = WebDriverWait(driver, 1).until(
                        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, '.product_box.normal'))
                    )
                except Exception as e:
                    camp_sites = []

                if camp_sites.__len__() > 0:
                    print('선택 가능한 곳 있음')
                    for camp_site in camp_sites:
                        selected_site = camp_site.get_attribute('alt')[:5]
                        if "이팝" in selected_site: continue
                        driver.maximize_window()
                        camp_site.click()
                        selected_day = WebDriverWait(driver, 1).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, '.select_day a'))
                        )
                        print("############# 찾았다!!!!!", time.strftime('%Y-%m-%d %H:%M:%S'))
                        print('@@@@@@@@@@@@@@@@@ [ 선택된 날짜:', selected_day.text, '선택된 곳:', selected_site,
                              ' ] @@@@@@@@@@@@@@@@@')
                        is_choose = True
                        break

                # 예약 하기
                if is_choose:
                    reserve_btn = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.clickReservation();"]')
                    reserve_btn.click()
                    break
    except Exception as e:
        print('###################################')
        print('select_day 예외 발생', e)
        select_day(count, date_arr)


def choose_camp_type(camp_type_index):
    try:
        camp_type = driver.find_elements(By.CSS_SELECTOR, '[name="product_group_code"]')
        camp_type[camp_type_index].click()
    except Exception as e:
        print('choose camp type 예외 발생', e)


def find_selectable_date_index():
    # 왼쪽 캘린더에서 선택 가능한 날짜 인덱스 찾기
    calendar = driver.find_elements(By.CSS_SELECTOR, '#calendarTable tbody td')
    selectable_arr = []
    # filteredCal = [day for day in calendar if (idx + 1) % 7 == 0]
    for idx, cal in enumerate(calendar):
        if (idx + 1) % 7 != 0: continue
        if "available" in cal.get_attribute('class') or "select_day" in cal.get_attribute('class'):
            selectable_arr.append(idx)
    print(len(calendar), len(selectable_arr), "selectable_arr: ", selectable_arr)
    return selectable_arr


def start(month_type=1):
    date_arr = []
    try:
        close_notice()
        login()

        # 캠핑존 선택
        # 0: 가족캠핑장 (이화는 텐트X)
        # 1: 오토캠핑장 (텐트X)
        # 2: 매화캠핑장
        # choose_camp_type(2)

        # 다음달 선택
        if month_type == 2:
            next_month()
            print("다음달을 탐색합니다.")
        else:
            print("이번달을 탐색합니다.")

        date_arr = find_selectable_date_index()

        count = 0
        select_day(count, date_arr)
        print("종료")
    except Exception as e:
        print('예외 발생', e)
        driver.refresh()
        close_notice()
        select_day(0, date_arr)
        # driver.close()


def open_browser():
    driver.get(
        'https://camp.xticket.kr/web/main?shopEncode=5f9422e223671b122a7f2c94f4e15c6f71cd1a49141314cf19adccb98162b5b0')


def parse_args():
    # 명령줄 인수를 받아 변수에 저장
    # input_value = int(sys.argv[1])  # 첫 번째 인수를 받음

    parser = argparse.ArgumentParser()
    parser.add_argument("value", nargs="?", type=int, default=1)
    args = parser.parse_args()
    return args.value


# 전역 변수
driver = set_chrome_driver()


if __name__ == "__main__":
    month_type = parse_args()

    open_browser()
    start(month_type)
