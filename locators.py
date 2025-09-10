LOCS = {
    # Input de búsqueda
    'SEARCH_BOX': "//input[@id='autocomplete-input']",
    # Contenedor principal de resultados
    'RESULTS_CONTAINER': "//div[@class='search-result']",

    # Primer contenedor de producto
    'CARD_CONTAINER': "(//div[@class='search-result__content'])[1]",

    # Información dentro del primer producto
    'PRODUCT_NAME': "//span[@class='product-card__title truncate']",
    'PRODUCT_RARITY': "//section[@class='product-card__rarity bottom-margin']",
    'MARKET_PRICE': "//span[@class='product-card__market-price--value']"
}