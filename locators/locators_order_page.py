NEXT_BUTTON = ('xpath', "//button[text()='Далее']")
ORDER_BUTTON = ('xpath', "//div[contains(@class,'Order_Buttons')]//button[text()='Заказать']")
CONFIRM_YES_BUTTON = ('xpath', "//div[contains(@class,'Order_Modal')]//button[text()='Да']")
CONFIRM_NO_BUTTON = ('xpath', "//div[contains(@class,'Order_Modal')]//button[text()='Нет']")
SUCCESS_MODAL = ('xpath', "//div[contains(@class,'Order_Modal') and contains(.,'Заказ оформлен')]")
SUCCESS_HEADER = ('xpath', "//div[contains(@class,'Order_Modal')]//div[contains(@class,'Order_ModalHeader')]")

OVERLAY = ('xpath', "//div[contains(@class,'Order_Overlay')]")
METRO_INPUT = ('xpath', "//input[@placeholder='* Станция метро']")
DATE_INPUT = ('xpath', "//input[@placeholder='* Когда привезти самокат']")
RENTAL_PERIOD_DROPDOWN = ('xpath', "//div[contains(@class,'Dropdown-control')]")

INPUT_BY_PLACEHOLDER = "//input[@placeholder='{placeholder}']"
METRO_OPTION_BY_STATION = "//button[contains(@class,'select-search__option') and contains(.,'{station}')]"
RENTAL_PERIOD_OPTION = "//div[contains(@class,'Dropdown-menu')]//div[text()='{period}']"
COLOR_CHECKBOX = "//label[contains(@class,'Checkbox_Label') and contains(text(),'{color}')]//input"
