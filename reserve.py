import time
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
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    return driver


driver = set_chrome_driver()

driver.get(
    'https://camp.xticket.kr/web/main?shopEncode=5f9422e223671b122a7f2c94f4e15c6f71cd1a49141314cf19adccb98162b5b0')


def close_notice():
    # notice 닫기
    try:
        notice_btns = driver.find_elements(By.CSS_SELECTOR, ".notice .layer button")
        notice_btns.reverse()
        for btn in notice_btns:
            btn.click()
    except Exception as e:
        print('close_notice 예외발생', e)


def next_month():
    next_month = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.goNextMonth()"]')
    next_month.click()
    time.sleep(1)


def select_day(count):
    # 선택할 때 까지 무한반복
    isChoose = False
    try:
        # while isChoose == False:
        for i in range(1000):
            if (i + 1) % 3 == 0:
                driver.refresh()
                close_notice()
                # choose_camp_type(2)

                next_month()

            if isChoose: break
            count = count + 1
            print("count: ", count)
            for idx in idx_arr:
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
                    print('선택가능한 곳 있음')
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
                        isChoose = True
                        break
                else:
                    print('선택가능한 곳 없음')

                # 예약하기
                if isChoose:
                    reserve_btn = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.clickReservation();"]')
                    reserve_btn.click()
                    break
    except Exception as e:
        print('###################################')
        print('select_day 예외발생', e)
        select_day(count)


def choose_camp_type(type):
    try:
        camp_type = driver.find_elements(By.CSS_SELECTOR, '[name="product_group_code"]')
        camp_type[type].click()
    except Exception as e:
        print('choose camp type 예외발생', e)


try:
    close_notice()

    # 로그인하기
    login_id = driver.find_element(By.CSS_SELECTOR, "#login_id")
    login_pwd = driver.find_element(By.CSS_SELECTOR, "#login_passwd")
    login_id.send_keys('tjdwhd3345')
    login_pwd.send_keys('rmflsdnpdl911')
    login_btn = driver.find_element(By.CSS_SELECTOR, 'a[href="javascript:model.login()"]')
    login_btn.click()

    # 캠핑존 선택
    # 0: 가족캠핑장 (이화는 텐트X)
    # 1: 오토캠핑장 (텐트X)
    # 2: 매화캠핑장
    # choose_camp_type(2)

    # 다음달 선택
    next_month()

    # 왼쪽 캘린더에서 선택가능한 날짜 인덱스 찾기
    calendar = driver.find_elements(By.CSS_SELECTOR, '#calendarTable tbody td')
    idx_arr = []
    for idx, cal in enumerate(calendar):
        if "available" in cal.get_attribute('class') or "select_day" in cal.get_attribute('class'):
            idx_arr.append(idx)
    print(len(calendar), len(idx_arr), "idx_arr: ", idx_arr)

    count = 0
    select_day(count)
    print("종료")
except Exception as e:
    print('예외 발생', e)
    driver.refresh()
    close_notice()
    select_day()
    # driver.close()
