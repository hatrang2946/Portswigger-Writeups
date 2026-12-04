# Write-up: Username enumeration via response timing  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-response-timing  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Find correct username and password in the provided list 

## Background  
### X-Forwarded-For  
The X-Forwarded-For (XFF) header is an HTTP header used to identify the original IP address of a client connecting through a proxy.  
In this lab, the application uses this header to identify clients for rate limiting. By changing its value, I could make requests appear to come from different IP addresses and bypass the rate limit.  
### Rate limiting   
Rate limiting is a control mechanism that caps how many requests a user or system can make within a defined time window.  
### Pitchfork attack   
Pitchfork attack uses multiple payload sets and pairs payloads from each set by their corresponding positions  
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
In Burp Repeater, I added `X-Forwarded-For: 1` in the headers of the request  
![X-Forwarded-For header](img/05-xff.png)  
After sending the modified request, the warning no longer existed in the response. This indicated that changing the `X-Forwarded-For` header value allowed me to bypass the application's rate limiting mechanism.   

### 3. Find correct username in the list  
I sent the request to Burp Intruder   
I selected the value of **X-Forward-For** header `X-Forwarded-For: §1§` and the value of username `username=§test§` as the payload positions and clicked **Add §**  
I used the first payload position to change the **X-Forwarded-For** value for each request, while the second payload position was used to test different usernames. This allowed me to avoid triggering the rate limit during the enumeration process.  
At this time, you should add more index for the value of the password. If the password is longer, the response time with valid username will be noticeably different. Because when the username was valid, it took time to hash the password even if the password was wrong.  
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
After sending the attack, the result showed that the response with `username=oracle` had a longer response time than the others.   
This happened because the application performed password hashing when the username existed, even though the password was incorrect. This caused a longer response time.  
Therefore, valid username was `oracle`  
![Valid username](img/08-username.png)  

### 4. Find correct password in the list   
I clicked `clear §` on `username=§test§` and replaced `test` with `oracle`  
Similar as finding username, I added § for `password=§123§`, used **Pitchfork attack**, cleared the old list and pasted the list of **candidate passwords** for payload 2   
![Payload for username](img/09-payload-password.png)  
After sending the attack, the response with `password=moon` got status **302**, while the others got status **200**  
This indicated that the application responded differently when the correct password was submitted  
![Correct password](img/10-password.png)
Therefore, correct password was `moon`  

### 5. Log in  
I returned the lab page and used username and password which were found to log in  
`Username: oracle`  
`Password: moon`  
And the lab was solved  
![Lab solved](img/11-lab-solved.png)




