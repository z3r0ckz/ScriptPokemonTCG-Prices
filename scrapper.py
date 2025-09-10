import asyncio
from playwright.async_api import async_playwright
from locators import LOCS
from excel_utils import read_input, write_output

INPUT_FILE = 'Data/input.xlsx'
OUTPUT_FILE = 'Data/output.xlsx'


async def scrape_card(card_name, page):
    """Busca una carta en TCGPlayer y retorna SOLO el primer resultado"""
    # Limpiar y escribir en el buscador
    await page.fill(LOCS['SEARCH_BOX'], "")
    await page.fill(LOCS['SEARCH_BOX'], card_name)
    await page.keyboard.press('Enter')

    # Esperar resultados
    await page.wait_for_selector(LOCS['RESULTS_CONTAINER'])

    # Tomar solo el primer resultado
    first_card = await page.query_selector(LOCS['CARD_CONTAINER'])
    if not first_card:
        return [{'Nombre': card_name, 'Rareza': "N/A", 'Precio': "N/A"}]

    # Extraer nombre, rareza y precio
    name_el = await first_card.query_selector(LOCS['PRODUCT_NAME'])
    rarity_el = await first_card.query_selector(LOCS['PRODUCT_RARITY'])
    price_el = await first_card.query_selector(LOCS['MARKET_PRICE'])

    name = await name_el.inner_text() if name_el else "N/A"
    rare = await rarity_el.inner_text() if rarity_el else "N/A"
    price = await price_el.inner_text() if price_el else "N/A"

    return [{'Nombre': name, 'Rareza': rare, 'Precio': price}]


async def main():
    input_list = read_input(INPUT_FILE)
    all_results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto('https://www.tcgplayer.com/')

        for card in input_list:
            print(f"Buscando: {card}")
            results = await scrape_card(card, page)
            all_results.extend(results)

        await browser.close()

    write_output(OUTPUT_FILE, all_results)
    print(f"✅ Scraping terminado. Resultados guardados en {OUTPUT_FILE}")


if __name__ == '__main__':
    asyncio.run(main())