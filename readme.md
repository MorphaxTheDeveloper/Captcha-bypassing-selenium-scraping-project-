# Captcha bypassing selenium scraping project 

 
 I wanted to scrape a website, but it has a captcha protection.

 captcha was looking like that

 ![alt text](catcha.png)

 So i decided to use opencv library to clean the image

 Then i used google cloud vision api to detect the numbers on cleaned image (~80%)

 I used selenium for that project because it's easy to use and it takes a big time to scrape with curl, requests etc..

 After scraping process it sends a message through telegram if the appointment is active or not 

 Actually i wanted to share it as a tool but unfortunately i had to edit the original code for legal purposes.