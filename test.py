from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()

# Step 1: Open GUVI website
driver.get("https://www.guvi.in/")
time.sleep(3)

# Example element (Course menu item)
element = driver.find_element(By.XPATH, "//a[contains(text(),'Course')]")

# -------------------------------
# ✅ RELATIVE XPATH
# -------------------------------

# 1) Parent element
parent = driver.find_element(By.XPATH, "//a[contains(text(),'Course')]/parent::*")
print("Parent:", parent.tag_name)

# 2) First child of parent
first_child = driver.find_element(By.XPATH, "//a[contains(text(),'Course')]/parent::*/*[1]")
print("First Child:", first_child.tag_name)

# 3) Second sibling (following sibling)
try:
    second_sibling = driver.find_element(By.XPATH, "//a[contains(text(),'Course')]/following-sibling::*[2]")
    print("Second Sibling:", second_sibling.text)
except:
    print("Second sibling not found")

# 4) Parent of element with href
parent_href = driver.find_element(By.XPATH, "//*[@href]/parent::*")
print("Parent of href element:", parent_href.tag_name)

# -------------------------------
# ✅ XPATH AXES
# -------------------------------

# 5) All ancestors
ancestors = driver.find_elements(By.XPATH, "//a[contains(text(),'Course')]/ancestor::*")
print("Ancestors count:", len(ancestors))

# 6) Following siblings
following_siblings = driver.find_elements(By.XPATH, "//a[contains(text(),'Course')]/following-sibling::*")
print("Following siblings count:", len(following_siblings))

# 7) Preceding elements
preceding_elements = driver.find_elements(By.XPATH, "//a[contains(text(),'Course')]/preceding::*")
print("Preceding elements count:", len(preceding_elements))

# Wait before closing
time.sleep(5)

# Close browser
driver.quit()