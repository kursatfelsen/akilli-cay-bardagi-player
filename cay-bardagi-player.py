from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import os
import csv
import random
import time

INTERACTIVE = False

# You can also use the page that embeds the iframe,
# but going straight to the embed URL is easier:
GAME_URL = "https://www.rekoroyun.net/embed/akilli-cay-bardagi/"
CSV_PATH = "cay_bardagi_log.csv"

EVET = 1
HAYIR = 0
RASTGELE = -1
EMINDEGILIM = 2

ANSWER_MAP = {
    EVET: "Evet",
    HAYIR: "Hayır",
    RASTGELE: "Rastgele",
    EMINDEGILIM: "Emin Değilim",
}

CAY_BARDAGI_SAYISI = 100

TAHMIN_EDILECEK_OBJE = "bilgisayar"

mum_questions = {
    "yiyilip": HAYIR, # Bu şey yiyilip, içilebilen bir şey mi?
    "havaya": EVET, #Bir insanın kolayca havaya kaldırabileceği bir şey mi bu?
    "cebinde": RASTGELE, #Cebinde taşıyabilir misin bu şeyi?
    "içine": HAYIR, # Bu şeyin içine bir şey konulur mu?
    "esnek": HAYIR, # Bu şey esnek ya da yumuşak mı? Yani sıkılınca kırılmadan şekli değişebilir mi?
    "sap": HAYIR, # Bu şeyin genellikle bir sapı var mıdır?
    "dört": HAYIR, # Genellikle dört köşesi mi vardır bu şeyin?
    "yatak": RASTGELE, # Ortalama bir yatak odasında bulunabilir mi bu şey?
    "katlanabilir": HAYIR, # Kırılmadan katlanabilir mi bu şey?
    "yuvarlak": RASTGELE, # Bu şey genellikle yuvarlak mıdır?
    "metal": HAYIR, # Bu şey genellikle metalden mi yapılır?
    "mutfak": RASTGELE, # Ortalama bir mutfakta bulunabilir mi bu şey?
    "asılabilir": RASTGELE, # Duvara ya da tavana asılabilir mi bu şey?
    "elektrik": RASTGELE, # Bu șey pil ya da elektrik ile mi çalışır?
    "deliği": HAYIR, # Bu şeyin deliği var mıdır?
    "hareketli": HAYIR, # Hareketli bir parçası var mı bu şeyin?
    "cam": HAYIR, # Camdan yapılmış herhangi bir parçası varmıdır?
    "hediye": EVET, # Birine hediye olarak verilebilecek bir şey mi bu?
    "su": HAYIR, # Su ile yıkanır mı?
    "yumurta": RASTGELE, # Bu şey ortalama bir yumurtadan daha mı küçük?
    "yeşil": HAYIR, # Genellikle yeşil renkli bir şey mi bu?
    "uzun ve ince": RASTGELE, # Uzun ve ince bir șey mi bu?
    "kol": HAYIR, # Kolu var mı bu şeyin?
    "yaprak": HAYIR, # Yaprakları olan bir şey mi bu?
    "beyaz": RASTGELE, # Genellikle beyaz renkte midir bu şey?
    "banyo": RASTGELE, # Ortalama bir banyo ya da tuvalette bulunabilir mi bu şey?
    "temizlik": HAYIR, # Temizlik yapmak için kullanılabilir mi?
    "canlı": HAYIR, # Bu şey bitki ya da hayvan gibi canlı bir şey mi?
    "kapağı": HAYIR, # Bu şeyin genellikle kapağı var mıdır?
    "kadın": RASTGELE, # Daha çok kadınlar mı kullanır?
    "çalışma": RASTGELE, # Çalışma masasında bulunabilen birşey mi bu?
    "kokan": HAYIR, # Kötü kokan bir şey mi bu?
    "market": EVET, # Ortalama bir mahalle marketinden ya da manavından satın alınabilecek bir şey mi bu?
    "salata": HAYIR, # Salataya konur mu?
    "mikrodalga": EVET, # Büyüklük olarak, mikrodalga fırının içine sığar mı bu şey?
    "çift": HAYIR, # genellikle çift olarak yani 2 tane mi bulununur?
    "pişirmek": HAYIR, # bu şey, bir şeyi pişirmek için kullanılır mı?
    "elinde": HAYIR, # bu şeyi kullanırken elinde tutman gerekir mi?
    "sivri": HAYIR, # sivri ucu var mı bu şeyin?
    "giyilebilir": HAYIR, # giyilebilir mi bu şey ya da vücuda takılabilir mi?
    "oyun": HAYIR, # bu şeyle oyun oynayabilir misin?
    "oturma": EVET, # ortalama bir oturma odasında bulunabilir mi bu şey?
    "müzik": HAYIR, # ses çıkarmak ya da müzik dinlemek amacıyla kullanılır mı bu şey?
    "yazın": HAYIR, # genellikle yazın mı görülür ya da kullanılır?
    "düğme": HAYIR, # düğmesi var mı bu şeyin ?
    "dışarı": HAYIR, # dışarı çıkarken yanına alınması gereken bir şey mi bu?
    "hareket": HAYIR, # hareket eder mi bu şey?
    "bilgi": HAYIR, # bilgi gösterir mi bu şey?
    "tamirat": HAYIR, # tamirat ya da tadilat için kullanılır mı?
    "vücud": HAYIR, # vücudun bir parçası mıdır bu şey?
    "soğuk": EVET, # genelikle soğuk havalarda görülen ya da kullanılan bir şey mi bu?
    "yüzer": HAYIR, # yüzer mi bu şey?
    "hayvan": HAYIR, # hayvanların ürettiği ya da hayvanlardan üretilen birşey mi bu?
}

questions = {
    "yiyilip": HAYIR, # Bu şey yiyilip, içilebilen bir şey mi?
    "havaya": RASTGELE, #Bir insanın kolayca havaya kaldırabileceği bir şey mi bu?
    "cebinde": HAYIR, #Cebinde taşıyabilir misin bu şeyi?
    "içine": EMINDEGILIM, # Bu şeyin içine bir şey konulur mu?
    "esnek": HAYIR, # Bu şey esnek ya da yumuşak mı? Yani sıkılınca kırılmadan şekli değişebilir mi?
    "sap": HAYIR, # Bu şeyin genellikle bir sapı var mıdır?
    "dört": RASTGELE, # Genellikle dört köşesi mi vardır bu şeyin?
    "yatak": EVET, # Ortalama bir yatak odasında bulunabilir mi bu şey?
    "katlanabilir": HAYIR, # Kırılmadan katlanabilir mi bu şey?
    "yuvarlak": HAYIR, # Bu şey genellikle yuvarlak mıdır?
    "metal": RASTGELE, # Bu şey genellikle metalden mi yapılır?
    "mutfak": HAYIR, # Ortalama bir mutfakta bulunabilir mi bu şey?
    "asılabilir": HAYIR, # Duvara ya da tavana asılabilir mi bu şey?
    "elektrik": EVET, # Bu șey pil ya da elektrik ile mi çalışır?
    "deliği": HAYIR, # Bu şeyin deliği var mıdır?
    "hareketli": HAYIR, # Hareketli bir parçası var mı bu şeyin?
    "cam": EVET, # Camdan yapılmış herhangi bir parçası varmıdır?
    "hediye": EVET, # Birine hediye olarak verilebilecek bir şey mi bu?
    "su": HAYIR, # Su ile yıkanır mı?
    "yumurta": HAYIR, # Bu şey ortalama bir yumurtadan daha mı küçük?
    "yeşil": HAYIR, # Genellikle yeşil renkli bir şey mi bu?
    "uzun ve ince": HAYIR, # Uzun ve ince bir șey mi bu?
    "kol": HAYIR, # Kolu var mı bu şeyin?
    "yaprak": HAYIR, # Yaprakları olan bir şey mi bu?
    "beyaz": RASTGELE, # Genellikle beyaz renkte midir bu şey?
    "banyo": HAYIR, # Ortalama bir banyo ya da tuvalette bulunabilir mi bu şey?
    "temizlik": HAYIR, # Temizlik yapmak için kullanılabilir mi?
    "canlı": HAYIR, # Bu şey bitki ya da hayvan gibi canlı bir şey mi?
    "kapağı": RASTGELE, # Bu şeyin genellikle kapağı var mıdır?
    "kadın": HAYIR, # Daha çok kadınlar mı kullanır?
    "çalışma": EVET, # Çalışma masasında bulunabilen birşey mi bu?
    "kokan": HAYIR, # Kötü kokan bir şey mi bu?
    "market": HAYIR, # Ortalama bir mahalle marketinden ya da manavından satın alınabilecek bir şey mi bu?
    "salata": HAYIR, # Salataya konur mu?
    "mikrodalga": HAYIR, # Büyüklük olarak, mikrodalga fırının içine sığar mı bu şey?
    "çift": HAYIR, # genellikle çift olarak yani 2 tane mi bulununur?
    "pişirmek": HAYIR, # bu şey, bir şeyi pişirmek için kullanılır mı?
    "elinde": HAYIR, # bu şeyi kullanırken elinde tutman gerekir mi?
    "sivri": HAYIR, # sivri ucu var mı bu şeyin?
    "giyilebilir": HAYIR, # giyilebilir mi bu şey ya da vücuda takılabilir mi?
    "oyun": EVET, # bu şeyle oyun oynayabilir misin?
    "oturma": EVET, # ortalama bir oturma odasında bulunabilir mi bu şey?
    "müzik": EVET, # ses çıkarmak ya da müzik dinlemek amacıyla kullanılır mı bu şey?
    "yazın": HAYIR, # genellikle yazın mı görülür ya da kullanılır?
    "düğme": EVET, # düğmesi var mı bu şeyin ?
    "dışarı": RASTGELE, # dışarı çıkarken yanına alınması gereken bir şey mi bu?
    "hareket": HAYIR, # hareket eder mi bu şey?
    "bilgi": EVET, # bilgi gösterir mi bu şey?
    "tamirat": HAYIR, # tamirat ya da tadilat için kullanılır mı?
    "vücud": HAYIR, # vücudun bir parçası mıdır bu şey?
    "soğuk": HAYIR, # genelikle soğuk havalarda görülen ya da kullanılan bir şey mi bu?
    "yüzer": HAYIR, # yüzer mi bu şey?
    "hayvan": HAYIR, # hayvanların ürettiği ya da hayvanlardan üretilen birşey mi bu?
}

def match_question(soru_text, questions):
    soru_lower = soru_text

    for key, value in questions.items():
        if key in soru_lower:
            return key, value   # return which key matched and what answer to give

    return None, None 

def click_with_js(driver, element):
    driver.execute_script("arguments[0].click();", element)

def main(run_id: int, driver=None):
    print(f"Starting the game run #{run_id}...")
    qa_log = []
    driver.get(GAME_URL)

    wait = WebDriverWait(driver, 20)
    

    overlay = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "first"))
    )

    click_with_js(driver, overlay)
    time.sleep(3) # TODO ayarla
    # --- 1) Click "Başla" twice ---
    
    for i in range(1):
        start_btn = wait.until(EC.element_to_be_clickable((By.ID, "button-basla")))
        print(f"Clicking Başla ({i+1}/2)")
        start_btn.click()
        time.sleep(2)

    # --- 2) Keep clicking "Evet" while #buttons is visible ---
    while True:
        try:
            buttons = wait.until(EC.presence_of_element_located((By.ID, "buttons")))
        except Exception as e:
            print("Could not find #buttons, stopping loop:", e)
            break

        display = buttons.value_of_css_property("display")
        if display == "none":
            print("#buttons is hidden (display: none), stopping click loop.")
            break

        try:
            #evet_btn = wait.until(EC.element_to_be_clickable((By.ID, "button-evet")))
            soru_metin = wait.until(EC.presence_of_element_located((By.ID, "soru-metin"))).get_attribute("innerHTML").lower()
            matched_key, answer = match_question(soru_metin, questions)
            if matched_key is None:
                
                if INTERACTIVE == True: 
                    print("\n⚠️  NO MATCH FOUND FOR THIS QUESTION:")
                    print(soru_metin)
                    # 1 — ask the new key
                    matched_key = input("Enter a new keyword to match this question: ").strip().lower()

                    # 2 — ask the answer
                    print("Enter answer type: 1 = EVET, 0 = HAYIR, -1 = RASTGELE")
                    while True:
                        try:
                            answer = int(input("Your answer: ").strip())
                            if answer in (EVET, HAYIR, RASTGELE):
                                break
                            print("Invalid. Enter 1, 0, or -1.")
                        except:
                            print("Must be a number (1, 0, or -1).")
                            
                    # 3 — update the dictionary
                    questions[matched_key] = answer
                    print(f"🎉 Added new rule: '{matched_key}' → {answer}")
                else:
                    answer = EMINDEGILIM

            if answer == EVET:
                driver.find_element(By.ID, "button-evet").click()
            elif answer == HAYIR:
                driver.find_element(By.ID, "button-hayir").click()
            elif answer == RASTGELE:
                if random.random() < 0.5:
                    driver.find_element(By.ID, "button-evet").click()
                else:
                    driver.find_element(By.ID, "button-hayir").click()
            elif answer == EMINDEGILIM:
                driver.find_element(By.ID, "button-emin-degilim").click()
            time.sleep(0.5)

            # log this question/answer
            qa_log.append(
                {
                    "run_id": run_id,
                    "question_index": len(qa_log) + 1,
                    "soru_text": soru_metin,
                    "soru_tipi": matched_key,
                    "answer": ANSWER_MAP[answer],
                }
            )

            
        except Exception as e:
            print('Could not click "Evet", stopping loop:', e)
            break
    
    print(questions)
    time.sleep(5)
    

    # --- 3) Scrape question and alternative example answers ---
    try:
        start_time = time.time()
        while True:
            soru_metin = wait.until(EC.presence_of_element_located((By.ID, "soru-metin"))).get_attribute("innerHTML").lower()
            time.sleep(0.2)
            if "alternatif" in soru_metin:
                break
            if time.time() - start_time > 5:
                print("Timeout: waited 5 seconds but 'alternatif' not found.")
                break
        soru_elem = wait.until(
            EC.presence_of_element_located((By.ID, "soru-metin"))
        )

        # Get the two spans
        spans = soru_elem.find_elements(By.TAG_NAME, "span")
        if len(spans) >= 2:
            main_word = spans[0].text.strip().lower()
            alt_text = spans[1].text.strip().lower()

            parts = alt_text.split(":", 1)
            alt_words = []
            if len(parts) > 1:
                alt_raw = parts[1]  # " kablo, şamdan"
                alt_words = [w.strip() for w in alt_raw.split(",") if w.strip()]

            final_correct = False
            if TAHMIN_EDILECEK_OBJE in main_word or TAHMIN_EDILECEK_OBJE in alt_text:
                final_correct = True
        elif len(spans) == 1:
            main_word = spans[0].text.strip().lower()
            alt_words = []
            final_correct = TAHMIN_EDILECEK_OBJE in main_word

    except Exception as e:
        print("Could not scrape soru-metin:", e)

    # Write all logged Q/A for this run to CSV
    try:
        file_exists = os.path.exists(CSV_PATH)
        fieldnames = [
            "run_id",
            "question_index",
            "soru_text",
            "soru_tipi",
            "answer",
            "final_main",
            "final_alt_1",
            "final_alt_2",
            "final_correct",
        ]
        with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            for row in qa_log:
                row_to_write = row.copy()
                row_to_write["final_main"] = main_word
                row_to_write["final_alt_1"] = alt_words[0] if len(alt_words) > 0 else ""
                row_to_write["final_alt_2"] = alt_words[1] if len(alt_words) > 1 else ""
                row_to_write["final_correct"] = final_correct
                writer.writerow(row_to_write)
        print(f"Logged {len(qa_log)} Q/A rows for run_id={run_id} to {CSV_PATH}")
    except Exception as e:
        print("Error writing CSV log:", e)



if __name__ == "__main__":
    driver = webdriver.Chrome()
    driver.maximize_window()
    for i in range(CAY_BARDAGI_SAYISI):
        print(f"\n===== RUN {i+1}/{CAY_BARDAGI_SAYISI} =====")
        try:
            main(i+1, driver=driver)
        except Exception as e:
                print(f"Error in run {i+1}:", e)
    input("Press Enter to quit browser...")
    driver.quit()
