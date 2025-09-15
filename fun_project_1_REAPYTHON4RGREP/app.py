import streamlit as st


PROFESI = {
    "Programmer": {"score": 0, "display_name": "Programmer"},
    "Designer": {"score": 0, "display_name": "Designer"},
    "Data_scientist": {"score": 0, "display_name": "Data Scientist"},
    #tambahan profesi
    "Product_manager": {"score": 0, "display_name": "Product Manager"},
    "Cybersecurity_specialist": {"score": 0, "display_name": "Cybersecurity Specialist"},

}
#PERTANYAAN
QUESTIONS = [
    {
        "question": "Apa yang paling kamu sukai?",
        "options": {
            "menyusun algoritma / debugging": "Programmer",
            "merancang tampilan dan pengalaman pengguna": "Designer",
            "Menganalisis data dan membuat model prediktif": "Data_scientist",
            "Merancang roadmap produk dan strategi fitur": "Product_manager",
            "Menjaga sistem dari ancaman keamanan": "Cybersecurity_specialist",
        }
    },
    {
        "question": "Jenis tugas mana yang paling membuatmu semangat?",
        "options": {
            "Coding dan optimisasi performa aplikasi": "Programmer",
            "Sketsa UI / mockup / branding": "Designer",
            "Visualisasi data & eksploratif insight": "Data_scientist",
            "Mengelola stakeholder dan timeline proyek": "Product_manager",
            "Penetration test & audit keamanan": "Cybersecurity_specialist",

        }
    },
    {
        'question': 'Apakah kamu lebih suka bekerja dengan ...?',
        'options': {
            'Logika, struktur, dan bahasa pemrograman': 'Programmer',
            'Warna, tipografi, dan layout': 'Designer',
            'Statistik, probabilitas, dan machine learning': 'Data_scientist',
            'Strategi bisnis, user feedback, dan usability': 'Product_manager',
            'Enkripsi, firewall, dan proteksi jaringan': 'Cybersecurity_specialist',
        }
    },
]

def main():
  st.title("QUIZIZ: Cek Bidang Profesi yang Bisa Kamu Tekuni")
  st.write("Jawab beberapa pertanyaan berikut untuk mengetahui profesi apa yang cocok untukmu")
  name = st.text_input("Masukkan Nama Kamu : ")
  if st.button("Mulai QUIZ"):
    st.write(f"HALO, {name}! Ayo kita mulai quiz seru ini")
  st.image("logo.jpg", caption="#SYAHR***SELALUBENAR", width=200)

  #state untuk menyimpan jawaban/skor
  if "scores" not in st.session_state:
    #inisiasi semua skor semua profesi jadi 0
    st.session_state.scores = {prof: 0 for prof in PROFESI.keys()}

  with st.form(key="quiz_form"):
    user_answers = []
    for idx, q in enumerate(QUESTIONS):
      st.write(f"**{idx+1}. {q["question"]}**")

      #buat radio buttons
      option = st.radio(
          label="",
          options=list(q["options"].keys()),
          key=f"question_{idx}"
      )
      user_answers.append((idx, option))

    submitted = st.form_submit_button("Lihat Hasil")

    if submitted:
      #reset skor
      for prof in st.session_state.scores:
        st.session_state.scores[prof] = 0

      #HITUNG skor berdasar jawaban
      for  idx, option in user_answers:
        chosen_prof = QUESTIONS[idx]["options"][option]
        st.session_state.scores[chosen_prof] += 1

      #cari profesi dgn skor tertinggi
      #jika tie, bisa pilih salah satu atau tampilkan beberapa
      max_score = max(st.session_state.scores.values())
      best = [prof for prof, score in st.session_state.scores.items() if score == max_score]

      #tampilkan hasil
      if len(best) == 1:
        prof = best[0]
        st.subheader(f"Kamu cocok menjadi **{PROFESI[prof]["display_name"]}**!")
      else:
        st.subheader("Kamu cocok dengan beberapa profesi berikut:")
        for prof in best:
          st.write(f"- {PROFESI[prof]["display_name"]}")

      #opsional
      st.write("### Skor untuk setiap profesi:")
      for prof, score in st.session_state.scores.items():
        st.write(f" {PROFESI[prof]["display_name"]}: {score}")

      #tambah gambar
      if "Programmer" in best:
        st.image("Programmer.jpg", caption="Selamat, kamu coder sejati")
      elif "Designer" in best:
        st.image("Designer.jpg", caption= "Seni dalam kreativitasmu")
      elif "Data_scientist" in best:
        st.image("Data_scientist.jpg", caption = "Data adalah sigmaa")
      elif "Product_manager" in best:
        st.image("Product_manager.jpg", caption = "Product manager kui sangar")
      elif "Cybersecurity_specialist" in best:
        st.image("Cyber_security.jpg", caption = "Kamu jagoan siber")

      
if __name__ == "__main__":
    main()