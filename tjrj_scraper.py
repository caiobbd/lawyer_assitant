from langchain.tools import tool
import urllib.parse
import json

@tool
def search_tjrj_jurisprudence(query: str) -> str:
    """Busca jurisprudências no Tribunal de Justiça do Rio de Janeiro (TJRJ).
    Recebe uma query (assunto) e retorna as decisões mais relevantes.
    """
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to eproc Jurisprudência
            url = "https://eproc1g.tjrj.jus.br/eproc/externo_controlador.php?acao=jurisprudencia@jurisprudencia/pesquisar"
            page.goto(url)
            
            # Fill the search field
            # The exact id/class might change, but we can target the input of type text.
            search_input = page.locator('input[type="text"]').first
            search_input.fill(query)
            
            # Click the submit button
            search_button = page.locator('button', has_text="Pesquisar").first
            if search_button.count() == 0:
                # Fallback to the known submit or search terms or button class
                search_button = page.get_by_role("button", name="Pesquisar").first
                
            search_button.click()
            
            # Wait for results network request to load
            page.wait_for_load_state('networkidle')
            
            # Since the page dynamically loads, wait for the actual list.
            # Usually results appear under a known div or list, we can just grab text within typical process descriptions
            # Here we extract elements that seem to hold "EMENTA", "Acórdão" etc.
            
            results = []
            
            # A rough extraction: Look for blocks that represent a jurisprudencia
            process_blocks = page.locator('.infraDetalhe').all() # Assuming infraDetalhe or similar classes are used. But eproc varies.
            if not process_blocks:
                # Dump general page body text if specific class fails
                text_content = page.locator('body').inner_text()
                # we return a truncated version to avoid blowing up LLM context
                return f"Resultados brutos (truncados): {text_content[:2000]}"
            
            for block in process_blocks[:3]:  # Top 3 results
                results.append(block.inner_text())
                
            browser.close()
            
            return "\\n\\n---\\n\\n".join(results)
            
    except Exception as e:
        return f"Erro ao acessar o portal do TJRJ: {str(e)}"
