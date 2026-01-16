import time

from pages.auth_page import AuthPage
from pages.lesson_page import LessonPage
from pages.home_page import HomePage




def test_auth_page(driver):
    driver.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver)
    auth_page.enter_phone_number("998908757669")
    time.sleep(3)
    auth_page.click_btn_login()
    auth_page.enter_password("KamalovIslom92_-")
    time.sleep(3)
    auth_page.click_btn_password()
    try:
        auth_page.click_btn_session()
        time.sleep(3)
        auth_page.click_btn_finish()
        time.sleep(5)
    except:
        pass

    lesson_page = LessonPage(driver)
    lesson_page.click_group()
    time.sleep(3)
    lesson_page.click_lesson()
    time.sleep(3)
    lesson_page.click_last_lesson()
    time.sleep(3)
    lesson_page.click_btn_play()
    time.sleep(5)

    home_page = HomePage(driver)
    home_page.click_avatar()
    time.sleep(3)
    home_page.click_btn_exit()
    time.sleep(3)
    home_page.click_exit_confirm()

