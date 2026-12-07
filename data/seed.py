"""Create/reset the local UPIP demo database. Every name and record here is fictional."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from database import Base, engine, SessionLocal
from models import Property, OwnershipEvent, Encumbrance, User
from auth.security import hash_password

URBAN = [
    ("UPIP-DL-U-0001", "A-14", "Saket", "A-14, Block A, Saket, New Delhi", "DORIS/2021/000184", "82 sq m"),
    ("UPIP-DL-U-0002", "B-72", "Dwarka Sector 12", "B-72, Sector 12, Dwarka, New Delhi", "DORIS/2019/000992", "120 sq m"),
    ("UPIP-DL-U-0003", "Flat 402", "Mayur Vihar Phase I", "Flat 402, Aakash Apartments, Mayur Vihar Phase I", "DORIS/2020/000473", "96 sq m"),
    ("UPIP-DL-U-0004", "C-18", "Vasant Kunj", "C-18, Pocket 3, Vasant Kunj, New Delhi", "DORIS/2018/000521", "180 sq m"),
    ("UPIP-DL-U-0005", "Shop 12", "Lajpat Nagar II", "Shop 12, Central Market, Lajpat Nagar II", "DORIS/2022/000063", "45 sq m"),
    ("UPIP-DL-U-0006", "D-55", "Rohini Sector 7", "D-55, Sector 7, Rohini, Delhi", "DORIS/2017/000805", "110 sq m"),
    ("UPIP-DL-U-0007", "Flat 808", "Nehru Place", "Flat 808, Orion Towers, Nehru Place, New Delhi", "DORIS/2023/000114", "74 sq m"),
    ("UPIP-DL-U-0008", "E-9", "Greater Kailash I", "E-9, Greater Kailash Part I, New Delhi", "DORIS/2016/000373", "205 sq m"),
    ("UPIP-DL-U-0009", "Plot 31", "Janakpuri", "Plot 31, Block C, Janakpuri, New Delhi", "DORIS/2021/000713", "90 sq m"),
    ("UPIP-DL-U-0010", "Flat 205", "Karol Bagh", "Flat 205, Metro Residency, Karol Bagh, Delhi", "DORIS/2024/000029", "68 sq m"),
    ("UPIP-DL-U-0011", "F-101", "Preet Vihar", "F-101, Preet Vihar, Delhi", "DORIS/2022/000859", "135 sq m"),
    ("UPIP-DL-U-0012", "Flat 17", "Hauz Khas", "Flat 17, Green View, Hauz Khas, New Delhi", "DORIS/2020/000676", "88 sq m"),
    ("UPIP-DL-U-0013", "G-4", "Patel Nagar", "G-4, West Patel Nagar, New Delhi", "DORIS/2019/000307", "101 sq m"),
    ("UPIP-DL-U-0014", "Flat 601", "Rajouri Garden", "Flat 601, Landmark Heights, Rajouri Garden", "DORIS/2023/000941", "77 sq m"),
    ("UPIP-DL-U-0015", "H-22", "Model Town", "H-22, Model Town II, Delhi", "DORIS/2018/000494", "155 sq m"),
    ("UPIP-DL-U-0016", "Plot 6", "Shahdara", "Plot 6, Naveen Shahdara, Delhi", "DORIS/2021/000362", "112 sq m"),
    ("UPIP-DL-U-0017", "Flat 303", "Paschim Vihar", "Flat 303, Sunflower Enclave, Paschim Vihar", "DORIS/2024/000418", "70 sq m"),
    ("UPIP-DL-U-0018", "J-90", "Kalkaji", "J-90, Kalkaji Extension, New Delhi", "DORIS/2022/000238", "98 sq m"),
]
RURAL = [
    ("UPIP-DL-R-0001", "Khasra 112/3", "Bawana", "Agricultural parcel, Village Bawana, North West Delhi", "112/3", "47", "1.25 acre"),
    ("UPIP-DL-R-0002", "Khasra 88/2", "Najafgarh", "Agricultural parcel, Village Kair, Najafgarh", "88/2", "19", "0.80 acre"),
    ("UPIP-DL-R-0003", "Khasra 204", "Narela", "Agricultural parcel, Village Alipur, Narela", "204", "63", "2.10 acre"),
    ("UPIP-DL-R-0004", "Khasra 51/7", "Mehrauli", "Agricultural parcel, Village Chhatarpur, Mehrauli", "51/7", "11", "0.55 acre"),
    ("UPIP-DL-R-0005", "Khasra 173/1", "Bawana", "Agricultural parcel, Village Puth Khurd, Bawana", "173/1", "29", "1.75 acre"),
    ("UPIP-DL-R-0006", "Khasra 39/4", "Najafgarh", "Agricultural parcel, Village Jharoda Kalan, Najafgarh", "39/4", "8", "0.90 acre"),
    ("UPIP-DL-R-0007", "Khasra 92", "Narela", "Agricultural parcel, Village Bankner, Narela", "92", "21", "1.40 acre"),
    ("UPIP-DL-R-0008", "Khasra 145/2", "Mehrauli", "Agricultural parcel, Village Fatehpur Beri, Mehrauli", "145/2", "55", "0.65 acre"),
    ("UPIP-DL-R-0009", "Khasra 67/9", "Bawana", "Agricultural parcel, Village Auchandi, Bawana", "67/9", "14", "1.05 acre"),
    ("UPIP-DL-R-0010", "Khasra 218/5", "Narela", "Agricultural parcel, Village Singhola, Narela", "218/5", "71", "1.90 acre"),
    ("UPIP-DL-R-0011", "Khasra 77/1", "Najafgarh", "Agricultural parcel, Village Dhansa, Najafgarh", "77/1", "32", "0.72 acre"),
    ("UPIP-DL-R-0012", "Khasra 301", "Mehrauli", "Agricultural parcel, Village Aya Nagar, Mehrauli", "301", "87", "1.18 acre"),
]
NAMES = ["Aditi Mehra", "Vikram Sethi", "Neha Kapoor", "Arjun Malhotra", "Pooja Bansal", "Karan Khanna", "Meera Nair", "Sanjay Gupta", "Ishita Rao", "Dev Anand", "Rakesh Kumar Sharma", "Tanya Jain", "Mohit Verma", "Kavita Arora", "Nikhil Batra", "Ritu Singh", "Aman Chawla", "Shreya Iyer", "Harish Yadav", "Nandita Bose", "Prakash Saini", "Sonal Chopra", "Ajay Dutta", "Rhea Shah", "Manoj Tiwari", "Anjali Das", "Yash Patel", "Sakshi Gupta", "Rohan Malhotra", "Pallavi Jain"]

def main():
    Base.metadata.drop_all(engine); Base.metadata.create_all(engine)
    db = SessionLocal()
    try:
        for username, role, name in [("citizen_demo", "citizen", "Aarav Citizen"), ("bank_demo", "bank_officer", "Priya Bank Officer"), ("official_demo", "government_official", "Nisha Government Official")]:
            db.add(User(username=username, password_hash=hash_password("Demo@123"), role=role, display_name=name))
        records = [(x, "urban") for x in URBAN] + [(x, "rural") for x in RURAL]
        for i, (row, kind) in enumerate(records):
            name = NAMES[i]
            if kind == "urban":
                upid, plot, locality, address, deed, area = row
                p = Property(upid=upid, kind=kind, plot_flat_no=plot, locality=locality, address=address, deed_no=deed, khasra_no=None, khewat_no=None, area=area, source_record_id=f"URB-{1000+i}")
            else:
                upid, plot, locality, address, khasra, khewat, area = row
                p = Property(upid=upid, kind=kind, plot_flat_no=plot, locality=locality, address=address, deed_no=None, khasra_no=khasra, khewat_no=khewat, area=area, source_record_id=f"RUR-{1000+i}")
            db.add(p); db.flush()
            # A realistic two-link history for many records.
            if i % 3 == 0:
                db.add(OwnershipEvent(property_id=p.id, owner_name=f"Previous Owner {i+1}", owner_address=f"{locality}, Delhi", acquired_date="2014-06-15", deed_number=f"HIST/{2014+i}/0{i+11}", event_type="Transfer", is_current=0))
            db.add(OwnershipEvent(property_id=p.id, owner_name=name, owner_address=address, acquired_date=f"{2018 + i % 7}-0{(i%8)+1}-12", deed_number=deed or f"MUT/{2020+i}/0{i+31}", event_type="Sale deed" if kind == "urban" else "Mutation", is_current=1))
            # Loan examples: U-0002 and R-0003 are named demo targets.
            if i in (1, 6, 20, 26):
                debtor = "R. K. Sharma" if i == 20 else name
                db.add(Encumbrance(property_id=p.id, source="CERSAI", lender=["Delhi Cooperative Bank", "National Housing Bank", "Janata Rural Bank", "Metro Finance Ltd."][i % 4], amount=[4200000, 1850000, 2600000, 900000][i % 4], registered_date="2025-04-18", status="Active", reference_no=f"CERSAI-2025-{7000+i}", debtor_name=debtor, debtor_address=address))
            # Company charge examples: U-0005 is named demo target.
            if i in (4, 13, 23):
                db.add(Encumbrance(property_id=p.id, source="MCA21", lender="Delhi Industrial Development Corporation", amount=[7500000, 3300000, 5100000][[4,13,23].index(i)], registered_date="2024-09-10", status="Active", reference_no=f"MCA-CHG-{9000+i}", debtor_name=name, debtor_address=address))
        db.commit()
        print("Seeded 30 fictional UPIP properties and three demo users into backend/upip.db")
    finally: db.close()

if __name__ == "__main__": main()
