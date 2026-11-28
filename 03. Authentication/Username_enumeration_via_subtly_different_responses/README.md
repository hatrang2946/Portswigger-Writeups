# Write-up: Username enumeration via subtly different responses  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-subtly-different-responses  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Find correct username and password in the provided list 

## Background  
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
In Burp Suite, I intercepted the POST request and sent it to Burp Repeater  
![Request](img/03-request.png)  

### 2. Find correct username in the list  
I sent the request to Burp Intruder   
I selected the value of username `username=§test§` as the payload position and clicked **Add §**  
I chose **Sniper attack** because there was only 1 payload position  
For the payload configuration:  
Payload type: `Simple list`  
I copy and paste the list of **candidate usernames**  
![Payload for username](img/04-payload-username.png)  
After sending attack, I chose **View Filter** in Intruder attack   
I entered `Invalid username and password.` in the field of View Filter and ticked `Negative search`. Negative search means that the content of the response is different with the filter.   
![View Filter](img/05-view-filter.png)  
After applying filter, the result just returned `ads` username  
![Correct Username](img/06-username.png)  
The response of this username returned `Invalid username or password` instead of `Invalid username or password.`  

### 3. Find correct password in the list   
I clicked `clear §` on `username=§test§` and replaced `test` with `ads`  
Similar as finding username, I added § for `password=§123§`, used **Sniper attack**, cleared the old list and pasted the list of **candidate passwords**  
![Payload for username](img/07-payload-password.png)  
After sending attack, the response with `password=monkey` got status **302**, while the others got status **200**  
This indicated that the application responded differently when the correct password was submitted  
![Correct password](img/08-password.png)
Therefore, correct password was `monkey`  

### 4. Log in  
I returned the lab page and used username and password which were found to log in  
`Username: ads`  
`Password: monkey`  
And the lab was solved  
![Lab solved](img/09-lab-solved.png)




