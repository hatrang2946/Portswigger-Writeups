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

### Pitchfork attack   
Pitchfork attack uses multiple payload sets and pairs payloads from each set by their corresponding positions  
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
Then, I tried again by sending 2 requests with wrong credentials and 1 request with the account the lab gave: `wiener:peter`
I didn't get any warning even though I had entered wrong credentials more than 3 times.  
This indicated that the server reset the session when the right user log in.   
In Burp Suite, I intercepted the POST request and sent it to Burp Repeater  
![Requets](img/04-request.png)  

### 2. Make 2 lists for payloads  
Firstly, I created a file txt called `passwords.txt` 
I copied the provided list of potential passwords and pasted into the file `passwords.txt`
I made a file python to make a list for username payloads and a list for password payloads: `brute_force,IP_block.py`    
**NOTES:** 2 files `passwords.txt` and `brute_force,IP_block.py` must be in the same directory  
After running the python file, it would print the lists of payloads for usernames and passwords.  

### 3. Burte-force attack  
I sent the request to Burp Intruder   
I selected the value of **usernamme** header `username=§test§` and the value of **password** `password=§123§` as the payload positions and clicked **Add §**  
I chose **Pitchfork attack** because there were 2 payload positions and I need to pair 2 payloads  
For the payload configuration:  
Payload 1-test:  
Payload type: `Simple list`    
I copy and paste the list of **candidat usernames** after running file python    
![Payload for username](img/05-payload-username.png)  
Payload 2-123:  
Payload type: `Simple list`   
I copy and paste the list of **candidate passwords** after running file python    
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
![Lab solved](img/06-lab-solved.png)  
