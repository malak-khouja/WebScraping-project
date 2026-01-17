from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import pandas as pd
import time

driver = webdriver.Chrome()
driver.get("https://www.tayara.tn/ads/c/Immobilier/l/Zaghouan/?page=1")
prices = []
page = 1
page_suiv = 2

try:
    while True:
        articles = WebDriverWait(driver,10).until(
            EC.presence_of_all_elements_located((By.TAG_NAME,"article"))
        )
        print(f"Page {page} : {len(articles)} articles trouvés")
        
        for article in articles:
            try:
                data = article.find_element(By.TAG_NAME, "data")
                price = data.get_attribute("value")
                
            except:
                price = "Non spécifiée"
            prices.append(price)
        
        try:
            next_button = driver.find_element(By.XPATH, f'//button[text()="{page_suiv}"]')
            driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
            driver.execute_script("arguments[0].click();", next_button)
            WebDriverWait(driver,10).until(
                EC.presence_of_all_elements_located((By.TAG_NAME,"article"))
            )
            page = page + 1
            page_suiv = page_suiv + 1
            
        except NoSuchElementException:
            print("Dernière page atteinte.")
            break
        
    df = pd.DataFrame({
        "Prix": prices,
    })
    print(df)
    df.to_csv("prix_immobilier_tayara.csv", index=False, encoding="utf-8-sig")
    
finally:
    driver.quit()