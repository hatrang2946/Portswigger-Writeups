# Write-up: Brute-forcing a stay-logged-in cookie  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/other-mechanisms/lab-brute-forcing-a-stay-logged-in-cookie  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Brute-force `Carlos's cookies` and access his `My account` page   

## Background    
### Brute-force  
Brute-force is an attack in which an attacker systematically tries multiple passwords against an account until the correct password is found.  
In this lab, I used a list of candidate passwords provided by PortSwigger to identify Carlos's password.  
### [Candidate passwords](https://portswigger.net/web-security/authentication/auth-lab-passwords)
A list of potential passwords provided by PortSwigger  
  
## Steps  
### 1. Establish a baseline  
Firstly, I clicked `My account` to log in with credentials the lab provided  
`Username: wiener`  
`Password: peter`  
I ticked `Stay logged in` to turn on stay-logged-in cookie  
In Burp Suite, I intercepted this GET request and sent it to Repeater  
![Requets](img/03-request.png)  
I copied the value of stay-logged-in cookie: `d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw`, pasted in Burp Decoder and chose Decode as `Base64`  
![Stay-logged-in cookie](img/04-stay-logged-in.png)  
Then, username and a string of characters were retrieved   
![String](img/05-string.png)  
I accessed `CrackStation` webpage, pasted string of characters and chose `Crack Hashes`    
**NOTES**: Because this lab was created for studying, we can use web online to crack private data. However, we should use offline open-source software like **Hashcat** to put private data   
After cracking, the result showed the type of hash and the value of passoword  
![Cracking](img/06-cracking.png)  

### 2. Find the correct password  
In Burp Repeater, I deleted the query path: `?id=wiener` and the value of session cookie `ryYwggwcS7IbbFAL5916tNSQ8Yn0BEFi`. Because they stores users' login information  
I sent the modified request to Burp Intruder to brute force the password  
I selected the value of **stay-logged-in** cookie `stay-logged-in=§d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw§` and clicked **Add §**  
I chose Sniper attack because there was only 1 payload  
For the payload configuration:  
Payload type: `Simple list`    
I copied and pasted the list of **candidate password**  
Payload processing: I added `Hash: MD5`, `Add Prefix: carlos:`, `Base64-encode`. Its sequence was hashing the list of passwords, adding prefix **carlos:** before the hashing string and finally encoding the string with **username:hashing string**  
![Payload](img/07-payload.png)  
After sending the attack, just 1 response got status **200**, while the others got status **302**  
This indicated that the application responded differently when the correct password was submitted  
![Intruder attack](img/08-attack.png)  

I returned to lab page and the lab was solved  
![Lab solved](img/09-lab-solved.png)  
