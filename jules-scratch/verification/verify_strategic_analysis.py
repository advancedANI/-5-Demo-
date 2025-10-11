
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:5000/ai-tools")
        page.get_by_role("button", name="วิเคราะห์เชิงกลยุทธ์").click()
        page.get_by_label("หัวข้อที่ต้องการวิเคราะห์").click()
        page.get_by_label("หัวข้อที่ต้องการวิเคราะห์").fill("การนำ AI มาใช้ในโรงพยาบาลเพื่อเพิ่มประสิทธิภาพ")
        page.get_by_role("button", name="เริ่มการวิเคราะห์").click()
        page.screenshot(path="jules-scratch/verification/strategic-analysis.png")
        browser.close()

run()
