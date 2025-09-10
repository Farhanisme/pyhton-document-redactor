# Python Document Redactor 🛡️

A powerful and flexible command-line tool to automatically censor specific words within various document types. This script can read `.txt`, `.docx`, and `.pdf` files, find words from a customizable "forbidden words" list, and replace them using one of three user-selected censoring styles.

The output for `.txt` and `.docx` files is saved in the original format, while text extracted and censored from `.pdf` files is saved as a new `.txt` file.

## Features
-   **Multi-Format Support**: Censors content in `.txt`, `.docx`, and `.pdf` files.
-   **Customizable Censor Styles**: Choose from three different modes:
    1.  **Full Censor**: `secret` -> `******`
    2.  **First Letter Visible**: `secret` -> `s*****`
    3.  **First & Last Letter Visible**: `secret` -> `s****t`
-   **External Word List**: Easily manage the list of words to be censored by editing a simple `.txt` file.
-   **Intelligent & Interactive**: The script prompts the user for choices and automatically detects the file type to apply the correct processing logic.

---

## 📂 Project Structure

Your project folder should contain the following files to run correctly:
```
- Your-Project-Folder/
  |-- sensor.py                     # The main Python script
  |-- kata_terlarang.txt            # Your list of forbidden words
  |-- laporan_lapangan.txt          # Sample .txt file for testing
  |-- direktif_operasional.docx     # Sample .docx file for testing
  |-- analisis_risiko.pdf           # Sample .pdf file for testing
```

---

## 🛠️ Setup and Installation

Follow these steps to set up the project and its dependencies.

### Step 1: Clone the Repository
Get the project files onto your local machine.
```bash
git clone [https://github.com/your-username/python-document-redactor.git](https://github.com/your-username/python-document-redactor.git)
cd python-document-redactor
```

### Step 2: Set Up a Virtual Environment (Highly Recommended)
This keeps your project's dependencies isolated.

* **On Windows**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```
* **On macOS / Linux**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

### Step 3: Install Required Libraries
This project requires special libraries to handle `.docx` and `.pdf` files.
* **For Word Documents (`.docx`)**:
    ```bash
    pip install python-docx
    ```
* **For PDF Documents (`.pdf`)**:
    ```bash
    pip install pypdf
    ```

---

## ⚙️ Configuration

Before running the script, configure your list of forbidden words.

1.  Open the `kata_terlarang.txt` file.
2.  Add the words you want to censor, with each word on a new line. The script is case-insensitive, so you don't need to add different variations.

**Example `kata_terlarang.txt`:**
```txt
rahasia
anggaran
klien
strategi
kompetitor
gagal
darurat
sulit
keuntungan
sandi
```

---

## 🚀 How to Run the Script

The script is fully interactive.

1.  Make sure your sample documents (`.txt`, `.docx`, `.pdf`) and `kata_terlarang.txt` are in the same directory as `sensor.py`.
2.  Open your terminal in that directory.
3.  Run the script:
    ```bash
    python sensor.py
    ```
4.  **Select a Censor Mode**: First, the script will ask you to choose a censoring style. Enter `1`, `2`, or `3`.
5.  **Enter the Filename**: Next, the script will ask for the name of the file you want to process. Type the full filename, including its extension (e.g., `analisis_risiko.pdf`).

### Terminal Interaction Example
```
Pilih mode sensor:
1: Sensor Penuh (contoh: *****)
2: Sisakan Huruf Depan (contoh: s****)
3: Sisakan Huruf Depan & Belakang (contoh: s***t)
Masukkan pilihan (1/2/3): 3

Masukkan nama file yang ingin disensor (termasuk ekstensinya): direktif_operasional.docx

Memproses 'direktif_operasional.docx'...
✅ File DOCX 'direktif_operasional.docx' telah disensor dan disimpan sebagai 'direktif_operasional_tersensor.docx'
```

---

## 🎯 Understanding the Output

The script will generate a new file with `_tersensor` added to its name. The output format and content will depend on the censor mode you selected.

**Note on PDF Files**: Due to the complexity of the PDF format, the censored content from a `.pdf` file will be saved as a new `.txt` file (e.g., `analisis_risiko_tersensor.txt`). This ensures the content is reliably censored without risking a corrupted PDF file.

### Censor Style Examples

Let's use the forbidden word **`strategi`** (8 letters) as an example.

* **If you choose Mode 1 (Full Censor):**
    * The word `strategi` will become `********`.

* **If you choose Mode 2 (First Letter Visible):**
    * The word `strategi` will become `s*******`.

* **If you choose Mode 3 (First & Last Letter Visible):**
    * The word `strategi` will become `s******i`.