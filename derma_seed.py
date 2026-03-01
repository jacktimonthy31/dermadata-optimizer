import os 
import pandas as pd 
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta
import random
import getpass

#Database nyaa
def seed_database():
    print("🛡️ Sistem Keamanan Aktif")
    print("Silakan copy URL Supabase kamu, lalu klik kanan/paste di terminal ini.")
    print("💡 Catatan: Teks yang kamu paste TIDAK AKAN MUNCUL di layar. Langsung tekan Enter saja setelah paste.\n")

    DATABASE_URL = getpass.getpass("Masukkan URL Supabase: ")

    try:
        engine = create_engine(DATABASE_URL)
        with engine.connect() as conn:
            print("\n Koneksi berhasil...")
            products = [
                {'product_id': 1, 'brand': 'Hadalabo', 'product_name': 'Facial Wash', 'category': 'Cleanser', 'finish_type': 'Natural', 'active_ingredients': ['Hyaluronic Acid']},
                {'product_id': 2, 'brand': 'Skin1004', 'product_name': 'Probio Toner', 'category': 'Toner', 'finish_type': 'Natural', 'active_ingredients': ['Probiotics']},
                {'product_id': 3, 'brand': 'Skin1004', 'product_name': 'Pink Ampoule', 'category': 'Serum', 'finish_type': 'Natural', 'active_ingredients': ['Niacinamide', 'Centella']},
                {'product_id': 4, 'brand': 'Soulyu', 'product_name': 'Moisturizer', 'category': 'Moisturizer', 'finish_type': 'Natural', 'active_ingredients': ['Ceramide']},
                {'product_id': 5, 'brand': 'Skin1004', 'product_name': 'Tone Up Brightening', 'category': 'Moisturizer', 'finish_type': 'Brightening', 'active_ingredients': ['Vitamin C']},
                {'product_id': 6, 'brand': 'Biore', 'product_name': 'UV Face Milk', 'category': 'Sunscreen', 'finish_type': 'Matte', 'active_ingredients': ['Zinc Oxide']},
                {'product_id': 7, 'brand': 'Elformula', 'product_name': 'Peeling Serum', 'category': 'Exfoliator', 'finish_type': 'Natural', 'active_ingredients': ['AHA', 'BHA', 'PHA']}
            ]

            df_products = pd.DataFrame(products)
            df_products.to_sql('products', engine, if_exists='replace', index=False)
            print("Katalog berhasil diunggah.")

            print("Membuat Profil pengguna MVP")
            conn.execute(text("DROP TABLE IF EXISTS user_profiles CASCADE;"))
            conn.execute(text("""
                CREATE TABLE user_profiles (
                    user_id SERIAL PRIMARY KEY,
                    username VARCHAR(50),
                    skin_tone VARCHAR(50),
                    skin_type VARCHAR(50),
                    environment VARCHAR(50),
                    primary_concerns TEXT[]
                );
            """))
            conn.execute(text("""
                INSERT INTO user_profiles (username, skin_tone, skin_type, environment, primary_concerns)
                VALUES ('BetaTester1', 'Tan', 'Combination', 'Non-AC Room', ARRAY['Large Pores', 'PIH']);
            """))
            conn.commit()

            print("Mensimulasikan rutinitas harian (Pagi & Malam)...")
            logs = []
            base_date = datetime.now() - timedelta(days=30)

            for i in range(30):
                current_date = base_date + timedelta(days=i)
                logs.append({
                    'user_id': 1,
                    'log_date': current_date.date(),
                    'routine_type': 'Morning',
                    'product_ids': [1, 2, 3, 4, 6], 
                    'skin_condition_score': random.randint(6, 8) + (i * 0.05) # Efek lambat tapi positif
                })
                
                # Night Routine: Wash, Toner, Ampoule, Tone Up Moist (Tidak pakai Elformula)
                logs.append({
                    'user_id': 1,
                    'log_date': current_date.date(),
                    'routine_type': 'Night',
                    'product_ids': [1, 2, 3, 5], 
                    'skin_condition_score': random.randint(7, 9) + (i * 0.05)
                })
            df_logs = pd.DataFrame(logs)
            df_logs.to_sql('daily_routines', engine, if_exists='replace', index=False)
            print("\n🚀 DONE! Semua data DermaData sudah masuk ke Supabase.")

    except Exception as e:
        print(f"\n❌ Oops, ada error: {e}")
        print("Pastikan URL yang kamu paste sudah benar dan komplit!")

if __name__ == "__main__":
    seed_database()