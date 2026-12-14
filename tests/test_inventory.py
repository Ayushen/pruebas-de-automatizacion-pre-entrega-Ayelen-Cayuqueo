from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

def test_inventory_page():
    driver = webdriver.Chrome()

    try:
        #Login check
        driver.get("https://www.saucedemo.com")

        usuario = driver.find_element(By.ID, "user-name")
        password = driver.find_element(By.ID, "password")
        boton_login = driver.find_element(By.ID, "login-button")

        usuario.send_keys("standard_user")
        password.send_keys("secret_sauce")

        boton_login.click()

#Verificar el titulo de la pagina
        assert driver.title == "Swag Labs"

# Validacion de comprobar que existan elementos visibles de la pagina

        productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
        assert len(productos) > 0

        primer_producto = productos[0]

        
        nombre_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name")
        precio_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price")
       
        assert nombre_producto.text == "Sauce Labs Backpack"
        assert precio_producto.text == "$29.99"

        "VErificar menu"

        menu=driver.find_element(By.ID, "react-burger-menu-btn")
        assert menu.is_displayed()

        #verificar filtro
        filtro=driver.find_element(By.CLASS_NAME, "product_sort_container")

        assert filtro.is_displayed()
    
    finally:
        driver.quit()