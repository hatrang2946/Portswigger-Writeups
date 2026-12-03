# Write-up: Username enumeration via responses timing  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-response-timing  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Find correct username and password in the provided list 

## Background  
### X-Forwareded-For  
The HTTP X-Forwarded-For header is used to identify the client's original IP address.  
In this lab, this header is used to change the IP address of the client.  
### Pitchfork attack   
Payload 1 will be paired sequentially with Payload 2  
### [Candidate usernames](https://portswigger.net/web-security/authentication/auth-lab-usernames)  
A list of potential usernames provided by PortSwigger  
### [Candidate passwords](https://portswigger.net/web-security/authentication/auth-lab-passwords)
A list of potential passwords provided by PortSwigger  

## Steps  
### 1. Establish a baseline  
Firstly, I clicked `My account` to log in  
`Username: test`  
`Password: 123`  
Username and Password can be filled with whatever you want  
After sending 5 requests with wrong credentials, I got the warning: too many requests and I could try again after 30 minutes  
![Warning](img/03-warning.png)
In Burp Suite, I intercepted the POST request and sent it to Burp Repeater  
![Request](img/04-request.png)  

### 2. Bypass rate limiting  
In Burp Repeater, I added `X-Forward-For: 1` in the headers of the request  
![X-Forwarded-For header](05-xff.png)
After sending the modified request, the warning no longer existed in the response. This means `X-Forwarded-For` header bypassed rate limiting   

### 3. Find correct username in the list  
I sent the request to Burp Intruder   
I selected the value of **X-Forward-For** header `X-Forwarded-For: §1§` and the value of username `username=§test§` as the payload positions and clicked **Add §**  
I chose **Pitchfork attack** because there were 2 payload positions and I need to pair 2 payloads  
For the payload configuration:  
Payload 1-1:  
Payload type: `Numbers`    
From: `2`  
To: `102`  
Step: `1`  
![Payload 1 XFF](img/06-payload-xff.png)  
Payload 2-test:
Payload type: `Simple list`   
I copy and paste the list of **candidate usernames**  
![Payload for username](img/07-payload-username.png)  
I sent the attack  
In the intruder attack, I clicked **Columns** and ticked **Response received** and **Response completed**  
All the responses had same Response received and Response completed except for response with `username=appserver`  
Therefore, valid username was `appserver`  
![Valid username](img/07-username.png)  
**Why was Response received different from Response completed**  

### 4. Find correct password in the list   
I clicked `clear §` on `username=§test§` and replaced `test` with `appserver`  
Similar as finding username, I added § for `password=§123§`, used **Pitchfork attack**, cleared the old list and pasted the list of **candidate passwords** for payload 2   
![Payload for username](img/08-payload-password.png)  
After sending attack, the response with `password=` got status **302**, while the others got status **200**  
This indicated that the application responded differently when the correct password was submitted  
![Correct password](img/09-password.png)
Therefore, correct password was ``  

### 4. Log in  
I returned the lab page and used username and password which were found to log in  
`Username: appserver`  
`Password: `  
And the lab was solved  
![Lab solved](img/08-lab-solved.png)




