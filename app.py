import streamlit as st
import random

# Sayfa Yapılandırması
st.set_page_config(page_title="PAEM 100 Final", page_icon="⭐", layout="centered")

# --- 100 NOKTA ATIŞI SORU VERİTABANI ---
if 'questions' not in st.session_state:
    st.session_state.questions = [
        # MEVZUAT (7068, PVSK, ETK)
        {"s": "Amirin suç teşkil eden emri karşısında memur?", "o": ["Yapar", "Yazılı ister", "Asla yapmaz", "Şikayet eder", "Sözlü yapar"], "c": "Asla yapmaz"},
        {"s": "7068'e göre 'İşkence yapmak' cezası?", "o": ["Maaş kesme", "24 ay durdurma", "İhraç", "Kınama", "Uyarma"], "c": "İhraç"},
        {"s": "PVSK'ya göre parmak izi kaç yıl saklanır?", "o": ["10", "40", "80", "100", "50"], "c": "80"},
        {"s": "Komiser Yardımcısı rütbe bekleme süresi?", "o": ["2", "3", "4", "5", "6"], "c": "3"},
        {"s": "Disiplin cezasına dava açma süresi kaç gün?", "o": ["15", "30", "45", "60", "90"], "c": "60"},
        {"s": "PVSK 4/A durdurma kriteri nedir?", "o": ["Şüphe", "İhbar", "Makul Sebep", "Zan", "Emir"], "c": "Makul Sebep"},
        {"s": "Polis Akademisi Başkanı'nı kim atar?", "o": ["EGM", "Bakan", "CB", "Vali", "YÖK"], "c": "CB"},
        {"s": "7068'e göre 'Yalan beyan' cezası?", "o": ["Kınama", "Maaş kesme", "Durdurma", "İhraç", "Uyarma"], "c": "Durdurma"},
        {"s": "Mecburi hizmet süresi kaç yıldır?", "o": ["4", "6", "8", "10", "15"], "c": "10"},
        {"s": "Önleme araması kararı kaç saatte hakime sunulur?", "o": ["12", "24", "48", "72", "96"], "c": "24"},
        {"s": "Komiser rütbe bekleme süresi?", "o": ["2", "3", "4", "5", "6"], "c": "4"},
        {"s": "Borçlarını kasten ödememek cezası?", "o": ["Uyarma", "Kınama", "Maaş Kesme", "Durdurma", "İhraç"], "c": "Maaş Kesme"},
        {"s": "Evlilik mazeret izni kaç gündür?", "o": ["3", "5", "7", "10", "15"], "c": "7"},
        {"s": "Siyasi partiye girmek cezası?", "o": ["Durdurma", "Maaş kesme", "İhraç", "Kınama", "Uyarma"], "c": "İhraç"},
        {"s": "Aylıktan kesme oranı en fazla kaçtır?", "o": ["1/2", "1/4", "1/5", "1/10", "1/30"], "c": "1/5"},
        {"s": "Toplu suçlarda gözaltı süresi max?", "o": ["2", "4", "7", "10", "15"], "c": "4"},
        {"s": "Soruşturma iznine itiraz nereye yapılır?", "o": ["İdare Mahk", "Bölge İdare", "Danıştay", "Yargıtay", "AYM"], "c": "Bölge İdare"},
        {"s": "Disiplin soruşturması açma zamanaşımı?", "o": ["1 ay", "6 ay", "1 yıl", "2 yıl", "5 yıl"], "c": "6 ay"},
        {"s": "PVSK Ek 4: Silah kullanmak için kaç ihtar?", "o": ["1", "2", "3", "Sayı yok", "5"], "c": "1"},
        {"s": "3. Sınıf Emniyet Müdürü rütbe süresi?", "o": ["2", "3", "4", "5", "6"], "c": "3"},
        {"s": "Silahı ihmalden kaybetmek cezası?", "o": ["Maaş kesme", "6 ay dur", "24 ay dur", "İhraç", "Kınama"], "c": "24 ay dur"},
        {"s": "Amire saygısızlık cezası?", "o": ["Kınama", "Maaş kesme", "Durdurma", "İhraç", "Uyarma"], "c": "Maaş kesme"},
        {"s": "İffetsiz kişiyle yaşamak cezası?", "o": ["Durdurma", "Maaş kesme", "İhraç", "Kınama", "Uyarma"], "c": "İhraç"},
        {"s": "Kumar oynatılan yere göz yummak?", "o": ["Durdurma", "Maaş kesme", "İhraç", "Kınama", "Uyarma"], "c": "İhraç"},
        {"s": "Gözaltı süresi (Adli) max kaç saattir?", "o": ["12", "24", "48", "72", "96"], "c": "24"},
        {"s": "Denetim ihmaliyle suç işlenmesine neden olmak?", "o": ["Kınama", "Maaş kesme", "Durdurma", "İhraç", "Uyarma"], "c": "İhraç"},
        {"s": "EGM Yüksek Disiplin Kurulu Başkanı?", "o": ["Bakan", "Genel Müdür", "Bakan Yrd", "Kurul Bşk", "Daire Bşk"], "c": "Genel Müdür"},
        {"s": "Polis Bakım ve Yardım Sandığı?", "o": ["POLSAN", "POLVAK", "BYS", "POYAS", "EGMVAK"], "c": "POLSAN"},
        {"s": "Bekçilerin çalışma saati başlangıcı?", "o": ["Saat 20:00", "Güneş batışı", "Saat 22:00", "Güneş doğuşu", "Amir seçer"], "c": "Güneş batışı"},
        {"s": "PVSK Madde 16 neyi düzenler?", "o": ["Durdurma", "Arama", "Silah Kullanma", "Parmak İzi", "Gözaltı"], "c": "Silah Kullanma"},
        {"s": "657 aday memurluk max süresi?", "o": ["1", "2", "3", "4", "5"], "c": "2"},
        {"s": "Emniyet amiri rütbe süresi?", "o": ["2", "3", "4", "5", "6"], "c": "4"},
        {"s": "Pasaport Kanunu Yeşil Pasaport derecesi?", "o": ["1-2-3", "1-2-3-4", "Sadece 1", "5 ve altı", "Her memur"], "c": "1-2-3"},
        {"s": "Başkomiser rütbe süresi?", "o": ["2", "3", "4", "5", "6"], "c": "3"},
        {"s": "Ölüm mazeret izni kaç gündür?", "o": ["3", "5", "7", "10", "15"], "c": "7"},
        {"s": "İdari yargı genel dava açma süresi?", "o": ["15", "30", "60", "90", "120"], "c": "60"},
        {"s": "Haksız suç isnat etmek cezası?", "o": ["Kınama", "Maaş kesme", "Durdurma", "İhraç", "Uyarma"], "c": "Durdurma"},
        {"s": "Görev yerini izinsiz terk etmek (24 saati geçerse)?", "o": ["Kınama", "Maaş kesme", "Durdurma", "İhraç", "Uyarma"], "c": "Durdurma"},
        {"s": "Kıyafet yönetmeliğini kim çıkarır?", "o": ["CB", "Bakanlık", "EGM", "TBMM", "Valilik"], "c": "Bakanlık"},
        {"s": "Rütbe terfiinde liyakat puanı yüzdesi?", "o": ["50", "70", "80", "90", "100"], "c": "90"},
        
        # ANAYASA & HUKUK
        {"s": "AYM üye sayısı?", "o": ["11", "13", "15", "17", "19"], "c": "15"},
        {"s": "AYM üyeleri kaç yıl için seçilir?", "o": ["4", "6", "9", "12", "15"], "c": "12"},
        {"s": "MGK Başkanı kimdir?", "o": ["CB", "Bakan", "Genelkurmay", "MSB", "Yrd"], "c": "CB"},
        {"s": "HSK Başkanı kimdir?", "o": ["Adalet Bak", "CB", "AYM Bşk", "Yargıtay Bşk", "Danıştay Bşk"], "c": "Adalet Bak"},
        {"s": "TBMM seçimleri kaç yılda bir?", "o": ["3", "4", "5", "6", "7"], "c": "5"},
        {"s": "Milletvekili seçilme yaşı?", "o": ["18", "21", "25", "30", "40"], "c": "18"},
        {"s": "Bakanlık kurmak ne ile olur?", "o": ["Kanun", "CBK", "Yönetmelik", "Tüzük", "Genelge"], "c": "CBK"},
        {"s": "OHAL max kaç ay için ilan edilir?", "o": ["2", "4", "6", "9", "12"], "c": "6"},
        {"s": "Siyasi parti kapatma davasını kim açar?", "o": ["Yargıtay Başsavcısı", "AYM Bşk", "CB", "TBMM", "Adalet Bak"], "c": "Yargıtay Başsavcısı"},
        {"s": "YSK kaç asıl üyeden oluşur?", "o": ["5", "7", "9", "11", "13"], "c": "7"},
        {"s": "DDK nereye bağlıdır?", "o": ["TBMM", "CB", "Sayıştay", "Danıştay", "YÖK"], "c": "CB"},
        {"s": "Mülkiyet hakkı ne ile sınırlanır?", "o": ["CBK", "Kanun", "Genelge", "Tüzük", "Yönetmelik"], "c": "Kanun"},
        {"s": "Sayıştay üyelerini kim seçer?", "o": ["CB", "TBMM", "Yargıtay", "Danıştay", "HSK"], "c": "TBMM"},
        {"s": "AİHM bireysel başvuru süresi kaç ay?", "o": ["2", "4", "6", "8", "12"], "c": "4"},
        {"s": "CB seçilme yaşı?", "o": ["18", "25", "30", "40", "45"], "c": "40"},
        {"s": "HSK kaç üyeden oluşur?", "o": ["11", "13", "15", "17", "21"], "c": "13"},
        {"s": "Kamu Başdenetçisini kim seçer?", "o": ["CB", "TBMM", "HSK", "Danıştay", "Yargıtay"], "c": "TBMM"},
        {"s": "YSK üyelerini kim seçer?", "o": ["CB", "TBMM", "Yargıtay-Danıştay", "AYM", "HSK"], "c": "Yargıtay-Danıştay"},
        {"s": "Anayasa kaç maddeden oluşur?", "o": ["150", "177", "180", "200", "100"], "c": "177"},
        {"s": "CB kanunu kaç günde onaylar?", "o": ["7", "10", "15", "20", "30"], "c": "15"},
        {"s": "Meclis tatili en fazla kaç aydır?", "o": ["1", "2", "3", "4", "5"], "c": "3"},
        {"s": "Sıkıyönetim hangi yıl kalktı?", "o": ["2010", "2017", "2018", "2023", "2007"], "c": "2017"},
        {"s": "Kanun teklifini kim yapabilir?", "o": ["CB", "Bakan", "Milletvekili", "Vatandaş", "Vali"], "c": "Milletvekili"},
        {"s": "Sayıştay nereye bağlı çalışır?", "o": ["CB", "TBMM", "Maliye", "Başbakanlık", "Yargıtay"], "c": "TBMM"},
        {"s": "Köy muhtarını kim uzaklaştırır?", "o": ["Kaymakam", "Vali", "Bakan", "Heyet", "Meclis"], "c": "Vali"},
        {"s": "Belediye başkanını kesin kim düşürür?", "o": ["Vali", "Bakan", "Danıştay", "AYM", "Meclis"], "c": "Danıştay"},
        {"s": "Uyuşmazlık Mahk. Başkanı nereden?", "o": ["AYM", "Yargıtay", "Danıştay", "Sayıştay", "TBMM"], "c": "AYM"},
        {"s": "Adli tatil ne zaman başlar?", "o": ["1 Tem", "20 Tem", "1 Ağu", "15 Tem", "1 Eyl"], "c": "20 Tem"},
        {"s": "Meclis soruşturması önerge imzası?", "o": ["301", "360", "400", "200", "150"], "c": "301"},
        {"s": "Anayasa değişikliği vekil onayı?", "o": ["301", "360", "400", "200", "150"], "c": "360"},
        {"s": "RTÜK kaç üyedir?", "o": ["7", "9", "11", "13", "15"], "c": "9"},
        {"s": "Memur mal bildirimi kaç yılda bir?", "o": ["1", "2", "3", "5", "10"], "c": "5"},
        {"s": "G-20 2024 nerede?", "o": ["Brezilya", "Hindistan", "Türkiye", "ABD", "Almanya"], "c": "Brezilya"},
        {"s": "YSK başkanı kimdir?", "o": ["En yaşlı üye", "CB atar", "Üyeler seçer", "TBMM seçer", "AYM seçer"], "c": "Üyeler seçer"},
        {"s": "Yönetmelikleri kim denetler?", "o": ["AYM", "Danıştay/İdare Mahk", "Yargıtay", "HSK", "TBMM"], "c": "Danıştay/İdare Mahk"},

        # GÜNCEL & TARİH & SİLAH
        {"s": "KAAN ilk uçuş yılı?", "o": ["2023", "2024", "2025", "2022", "2026"], "c": "2024"},
        {"s": "Alper Gezeravcı rütbesi?", "o": ["Binbaşı", "Yarbay", "Albay", "Yüzbaşı", "Astsubay"], "c": "Albay"},
        {"s": "Lozan Antlaşması yılı?", "o": ["1920", "1921", "1922", "1923", "1924"], "c": "1923"},
        {"s": "NATO'ya son katılan ülke?", "o": ["Finlandiya", "İsveç", "Ukrayna", "Makedonya", "İrlanda"], "c": "İsveç"},
        {"s": "İlk kurşun nerede atıldı?", "o": ["İzmir", "Dörtyol", "Maraş", "Antep", "Urfa"], "c": "Dörtyol"},
        {"s": "UNESCO 2023 mirası?", "o": ["Gordion", "Göbeklitepe", "Ani", "Efes", "Kapadokya"], "c": "Gordion"},
        {"s": "İlk kadın Başbakan?", "o": ["L. Aytaman", "T. Çiller", "M. Akşener", "A. Çelikel", "F. Şahin"], "c": "T. Çiller"},
        {"s": "İstiklal Marşı bestecisi?", "o": ["M. Akif", "O. Z. Üngör", "Z. Gökalp", "Y. Kemal", "F. Nafiz"], "c": "O. Z. Üngör"},
        {"s": "Interpol merkezi?", "o": ["Paris", "Lyon", "Brüksel", "Viyana", "Berlin"], "c": "Lyon"},
        {"s": "TL'den 6 sıfır ne zaman atıldı?", "o": ["2000", "2005", "2010", "1995", "2002"], "c": "2005"},
        {"s": "Hatay'ın katılım yılı?", "o": ["1938", "1939", "1940", "1923", "1924"], "c": "1939"},
        {"s": "Sinekli Bakkal romanı kimin?", "o": ["H. E. Adıvar", "R. Nuri", "Y. Kadri", "O. Pamuk", "Y. Kemal"], "c": "H. E. Adıvar"},
        {"s": "Atatürk soyadı yılı?", "o": ["1923", "1930", "1934", "1938", "1924"], "c": "1934"},
        {"s": "Karasuları genişliği kaç mil?", "o": ["3", "6", "12", "24", "200"], "c": "6"},
        {"s": "Rayyür nedir?", "o": ["Barut izi", "Yiv set izi", "Kapsül", "Namlu boyu", "Çekirdek"], "c": "Yiv set izi"},
        {"s": "İç balistik nedir?", "o": ["Namlu içi", "Namlu dışı", "Hedef", "Adli", "Fizik"], "c": "Namlu içi"},
        {"s": "Interpol başkanı görev süresi?", "o": ["2", "3", "4", "5", "6"], "c": "4"},
        {"s": "İzmir'de ilk kurşunu kim attı?", "o": ["H. Tahsin", "S. İmam", "Şahin Bey", "M. Çavuş", "Y. Ali"], "c": "H. Tahsin"},
        {"s": "TCK gece vakti?", "o": ["Batam +1s", "20:00", "Karanlık", "Doğuş -1s", "00:00"], "c": "Batam +1s"},
        {"s": "Soruşturmanın gizliliği ihlali hapis üst sınırı?", "o": ["1", "3", "5", "7", "10"], "c": "3"},
        {"s": "EGM hangi bakanlığa bağlı?", "o": ["MSB", "Adalet", "İçişleri", "Dışişleri", "CB"], "c": "İçişleri"},
        {"s": "AYM ne zaman kuruldu?", "o": ["1924", "1961", "1982", "1945", "1950"], "c": "1961"},
        {"s": "Nutuk hangi yılları kapsar?", "o": ["1919-23", "1919-27", "1923-38", "1915-20", "1920-30"], "c": "1919-27"},
        {"s": "Tırnak ne işe yarar?", "o": ["Ateşler", "Kovanı tutar", "Fırlatır", "Doldurur", "Emniyet"], "c": "Kovanı tutar"},
        {"s": "Kamu Görevlileri Etik Kurulu nereye bağlı?", "o": ["CB", "TBMM", "Bakanlık", "Danıştay", "Yargıtay"], "c": "CB"}
    ]
    random.shuffle(st.session_state.questions)

if 'idx' not in st.session_state: st.session_state.idx = 0
if 'skor' not in st.session_state: st.session_state.skor = 0

st.title("🚓 PAEM 100 SORU BANKASI")

if st.session_state.idx < len(st.session_state.questions):
    q = st.session_state.questions[st.session_state.idx]
    st.progress((st.session_state.idx + 1) / len(st.session_state.questions))
    st.subheader(f"Soru {st.session_state.idx + 1} / 100")
    st.info(q['s'])
    secim = st.radio("Seçenekler:", q['o'], key=f"q_{st.session_state.idx}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Onayla ✅"):
            if secim == q['c']:
                st.success("DOĞRU!")
                st.session_state.skor += 1
            else:
                st.error(f"YANLIŞ! Cevap: {q['c']}")
    with col2:
        if st.button("Sonraki ➡️"):
            st.session_state.idx += 1
            st.rerun()
else:
    st.balloons()
    st.header("🏁 Sınav Bitti!")
    st.metric("Skor", f"{st.session_state.skor} / 100")
    if st.button("Baştan Başlat 🔄"):
        st.session_state.idx = 0; st.session_state.skor = 0
        random.shuffle(st.session_state.questions)
        st.rerun()
