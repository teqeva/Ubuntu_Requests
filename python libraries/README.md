# Ubuntu Image Fetcher

### **“I am because we are.” — Ubuntu Philosophy**

This project is inspired by the Ubuntu principle of **community, sharing, respect, and practicality**.
It is a simple but meaningful Python script that connects to the global web community, fetches shared image resources, and stores them locally in an organized way.

---

## ✨ **Project Overview**

The **Ubuntu Image Fetcher** is a Python tool that:

* Prompts the user to enter a URL that points to an image
* Creates a directory called **Fetched_Images** (if it doesn’t already exist)
* Downloads the image from the internet using the `requests` library
* Saves it locally with the correct filename
* Handles errors gracefully, respecting that connections may fail

This project demonstrates basic Python programming, error handling, file management, and interacting with the web using HTTP requests.

---

## **Ubuntu Principles in This Project**

### **1. Community**

The script connects to the wider internet community by accessing resources shared globally.

### **2. Respect**

Errors are handled thoughtfully and gracefully — the program does not crash and provides helpful messages.

### **3. Sharing**

Downloaded images are stored neatly in the `Fetched_Images` directory for later viewing or sharing.

### **4. Practicality**

It is a practical tool that demonstrates real-world use of Python, requests, and filesystem management.

---

## 🧰 **Technologies Used**

* **Python 3**
* **Requests Library** – for fetching images over HTTP/HTTPS
* **os module** – for directory creation
* **urllib.parse** – for safe filename extraction

---

## 🚀 **How to Run the Program**

### **1. Clone this repository**

```bash
git clone https://github.com/yourusername/Ubuntu_Requests.git
cd Ubuntu_Requests
```

### **2. Install required libraries**

```bash
pip install requests
```

### **3. Run the script**

```bash
python ubuntu_image_fetcher.py
```

### **4. Enter the URL**

Provide any valid image URL when prompted.

### **5. Check the downloaded image**

Your downloaded images will appear in the folder:

```
Fetched_Images/
```

---

## 🧪 **Example Image URL**

```
https://example.com/image.jpg
```

---

## 🛡️ Error Handling

The script gracefully handles:

* Invalid URLs
* Connection errors
* Timeouts
* HTTP errors (404, 403, etc.)
* Unexpected exceptions

---

## 📂 **Project Structure**

```
Ubuntu_Requests/
│
├── ubuntu_image_fetcher.py
├── README.md
└── Fetched_Images/   (created automatically)

