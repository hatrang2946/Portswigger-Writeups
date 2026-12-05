# Write-up: Broken brute-force protection, IP block  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/password-based/lab-broken-bruteforce-protection-ip-block  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Brute-force `Carlos's password` and access his `My account` page   

## Background    
### Brute-force  
Brute-force is an attack in which an attacker systematically tries multiple passwords against an account until the correct password is found.  
In this lab, I used a list of candidate passwords provided by PortSwigger to identify Carlos's password.  
### Pitchfork attack   
Pitchfork attack uses multiple payload sets and pairs payloads from each set by their corresponding positions  
In this lab, I used two payload positions to alternate between **Carlos**'s account and the valid **Wiener** account. After each failed login attempt against Carlos, I used the valid credentials `wiener:peter` to reset the failed login attempts counter.  
### [Candidate passwords](https://portswigger.net/web-security/authentication/auth-lab-passwords)
A list of potential passwords provided by PortSwigger  
  
## Steps  
### 1. Establish a baseline  
Firstly, I clicked `My account` to log in  
`Username: test`  
`Password: 123`  
Username and Password can be filled with whatever you want  
After sending 3 requests with wrong credentials, I got the warning: too many requests and I could try again after 1 minute  
![Warning](img/03-warning.png)  
Then, I tried sending 2 requests with incorrect credentials, followed by a request using the valid account provided by the lab: `wiener:peter`.  
After successfully logging in with the valid credentials, the application allowed me to continue making login attempts without triggering the IP block.  
This indicated that a successful login reset the failed login attempts counter.  
In Burp Suite, I intercepted the POST request and sent it to Burp Repeater  
![Requets](img/04-request.png)  

### 2. Prepare payload lists  
Firstly, I created a file txt called `passwords.txt` 
I copied the provided list of potential passwords and pasted into the file `passwords.txt`
I made a file python to make a list for username payloads and a list for password payloads: `brute_force_IP_block.py`    
**NOTES:** 2 files `passwords.txt` and `brute_force_IP_block.py` must be in the same directory  
After running the python file, it would print the lists of payloads for usernames and passwords.  

### 3. Perform the brute-force attack  
I sent the request to Burp Intruder   
I selected the value of **username** `username=§test§` and the value of **password** `password=§123§` as the payload positions and clicked **Add §**  
I chose **Pitchfork attack** because there were 2 payload positions and I need to pair 2 payloads  
For the payload configuration:  
Payload 1-test:  
Payload type: `Simple list`    
I copied and pasted the list of **candidate usernames** after running file python    
![Payload for username](img/05-payload-username.png)  
Payload 2-123:  
Payload type: `Simple list`   
I copied and pasted the list of **candidate passwords** after running file python    
![Payload for password](img/06-payload-password.png)  
After sending the attack, the response with `username=carlos` and `password=moscow` got status **302**, while the others got status **200**  
This indicated that the application responded differently when the correct password was submitted  
![Correct password](img/07-password.png)
Therefore, correct password was `moscow`  

### 4. Sign in **carlos** user with new password  
I returned the lab page and clicked **My account**  
I entered the credentials:  
`username: carlos`  
`password: moscow`  
I successfully logged in as **carlos** user  

And the lab was solved  
![Lab solved](img/08-lab-solved.png)  
