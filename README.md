# Automatización de Pruebas QA - SauceDemo 
Proyecto de entrega del curso de Automatización QA,con el profesor Jose Daniel Montezuma Carreno  desarrollado en Python utilizando Selenium WebDriver y Pytest para automatizar y validar flujos funcionales sobre la pagina web SauceDemo (https://www.saucedemo.com/).
#Estudiante: Ayelen Elisabet Cayuqueo


## Propósito del proyecto Automatizar casos de prueba independientes sobre los flujos principales de la tienda virtual: 
1. **Autenticación (Login):** Inicio de sesión con credenciales válidas (`standard_user`), uso de esperas explícitas y validación de redirección a `/inventory.html` junto con los títulos esperados (`Swag Labs` y `Products`). 
2. **Navegación y verificación del catálogo:** Comprobación del título de la sección, verificación de productos visibles, lectura de nombre y precio del primer ítem y validación de elementos clave de la interfaz (menú lateral, selector de filtros y carrito). 
3. **Interacción con el carrito de compras:** Selección y agregado de un producto al carrito, verificación del incremento del contador dinámico y validación del ítem dentro de la vista `/cart.html`.

 ## Tecnologías utilizadas: Python 3.10, Selenium WebDriver (automatización de navegador y esperas explícitas `WebDriverWait`) 
## Pytest 9.2.0 (estructura de pruebas, fixtures y aserciones) 
## pytest-html (generación de reportes visuales de ejecución) 
## Git y GitHub (control de versiones) 
