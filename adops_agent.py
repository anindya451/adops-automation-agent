import os
import time
import re
from playwright.sync_api import sync_playwright

# --- PUBLIC CONFIGURATION ---
SESSION_FILE = "session_state.json" 
BASE_URL = "https://dsp.adtech-platform.com/dashboard" # Placeholder URL
DEFAULT_USER_NAME = "AdOpsUser" 

def get_inputs():
    print("--- AD OPS AUTOMATION AGENT ---")
    
    # 1. Credentials / User Context
    user_name = input(f"Enter your Dashboard User Name (Default: {DEFAULT_USER_NAME}): ").strip() or DEFAULT_USER_NAME
    
    # 2. Target Seat
    target_seat = input("Target Seat/Account (Name or ID): ").strip()
    
    # 3. Campaigns
    camp_input = input("Campaign IDs (comma separated): ").strip()
    ids = [x.strip() for x in camp_input.split(',') if x.strip()]
    if not ids:
        print("No IDs provided. Exiting.")
        exit()
        
    # 4. Vendors / Settings
    print("Enter Vendors/Settings to enable (comma separated)")
    vendor_input = input("   (Press Enter to skip): ").strip()
    vendors = [v.strip() for v in vendor_input.split(',') if v.strip()]
    
    return user_name, target_seat, ids, vendors

def handle_login(page, context):
    time.sleep(2)
    if "login" in page.url:
        print("\n--- AUTHENTICATION REQUIRED ---")
        print("1. Log in manually in the browser.")
        print("2. Wait for the Dashboard to load.")
        try:
            page.wait_for_selector("nav", timeout=0)
            context.storage_state(path=SESSION_FILE)
            print("Session saved securely.")
        except:
            pass

def smart_seat_switch(page, target_seat, user_name):
    print(f"\n--- ACCOUNT CHECK: '{target_seat}' ---")
    try:
        user_menu = page.locator("header a").filter(has_text=user_name).first
        
        if user_menu.count() == 0:
            print("User menu not found. Check login.")
            return

        if target_seat.lower() in user_menu.inner_text().lower():
            print(f"✅ Already on account '{target_seat}'.")
            return

        print(f"🔄 Switching to '{target_seat}'...")
        user_menu.click()
        
        page.get_by_text("Seat:", exact=False).click()
        
        print("   Searching for input box...")
        search_box = page.locator(".modal-content input, .modal-body input").first
        search_box.wait_for(state="visible", timeout=5000)

        search_box.click()
        search_box.fill(target_seat)
        time.sleep(1.5) 
        page.keyboard.press("Enter")
        
        try:
            page.get_by_role("button", name=re.compile("Update|Switch|Confirm")).click(timeout=2000)
        except:
            pass
            
        page.wait_for_load_state("networkidle")
        print("✅ Switch complete.")

    except Exception as e:
        print(f"⚠️ Manual intervention required: {e}")
        try:
            page.get_by_role("button", name="Cancel").click()
        except:
            pass

def process_campaign(page, camp_id, vendors):
    # Using placeholder URL structure
    target_url = f"{BASE_URL}/campaigns/{camp_id}/edit"
    print(f"\nProcessing ID: {camp_id}...")
    
    try:
        page.goto(target_url)
        page.wait_for_selector("text='Campaign Properties'", timeout=30000)
        page.get_by_role("link", name="Campaign Properties").click()

        print("  -> Checking Settings...")
        vendor_input = page.get_by_role("textbox", name=re.compile("Vendor|Partner|Measurement"))
        
        if not vendor_input.is_visible():
            print("  -> Toggle OFF. Searching for switch...")
            switches = page.locator(".switch-control, .toggle")
            for i in reversed(range(switches.count())):
                try:
                    switches.nth(i).click()
                    if vendor_input.is_visible(): break
                    else: switches.nth(i).click()
                except: continue

        if vendors:
            print(f"  -> Adding: {vendors}...")
            for vendor in vendors:
                vendor_input.click()
                vendor_input.fill(vendor)
                time.sleep(2)
                page.keyboard.press("Enter")
                time.sleep(0.5)

        print("  -> Saving...")
        page.locator("h1").first.click()
        page.get_by_role("button", name="Save").click(force=True)
        time.sleep(3)
        print("  -> Processed.")

    except Exception as e:
        print(f"  [!] Error: {e}")

def run_agent():
    user_name, target_seat, ids, vendors = get_inputs()
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state=SESSION_FILE) if os.path.exists(SESSION_FILE) else browser.new_context()
        
        page = context.new_page()
        page.goto(BASE_URL)
        handle_login(page, context)
        smart_seat_switch(page, target_seat, user_name)

        for cid in ids:
            process_campaign(page, cid, vendors)

        print("\nTask Complete.")
        browser.close()

if __name__ == "__main__":
    run_agent()
