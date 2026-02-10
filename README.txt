How to build and run the image.

1. Open Notepad

2. Write Dockerfile Code to execute

3. Save as "Dockerfile" in literal quotation marks with the file type being "All Files" to ml-inference-lab folder

4. Open Command Prompt in admin mode

5. Navigate to ml-inference-lab folder

6. Build Docker Image: docker build -t inference-service:v1 .

7. Run Docker Image: docker run -d -p 5000:5000 --name inference-service inference-service:v1