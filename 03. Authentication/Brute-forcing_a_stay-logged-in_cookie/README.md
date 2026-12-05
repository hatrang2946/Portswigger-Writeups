# Write-up: Brute-forcing a stay-logged-in cookie  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/other-mechanisms/lab-brute-forcing-a-stay-logged-in-cookie  
Difficulty: Practitioner  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Brute-force `Carlos's stay-logged-in` cookie and access his `My account` page   

## Background    
### Brute-force  
Brute-force is an attack in which an attacker systematically tries multiple passwords against an account until the correct password is found.  
In this lab, I used a list of candidate passwords provided by PortSwigger to generate and brute-force the `stay-logged-in` cookie.  
### Stay-logged-in cookie  
The `stay-logged-in` cookie stores the username and the MD5 hash of the user's password, separated by a colon and encoded using Base64.  
The cookie format is:  
`Base64(username:MD5(password))`  
In this lab, I decoded the cookie to identify its structure and discovered that it contained the username and an MD5 hash of the password.  
### Why was the cookie vulnerable?  
The application used Base64 encoding and an MD5 hash of the user's password to generate the `stay-logged-in` cookie.  
However, Base64 is only an encoding mechanism, not encryption. MD5 is also a fast hashing algorithm, making it easier to test large numbers of password candidates.  
Since the cookie did not contain a sufficiently unpredictable secret, an attacker could generate valid cookies by guessing passwords and applying the same transformation.  
### [Candidate passwords](https://portswigger.net/web-security/authentication/auth-lab-passwords)
A list of potential passwords provided by PortSwigger  
  
## Steps  
### 1. Establish a baseline  
Firstly, I clicked `My account` to log in using credentials provided by the lab   
`Username: wiener`  
`Password: peter`  
I ticked `Stay logged in` to turn on stay-logged-in cookie  
In Burp Suite, I intercepted this GET request and sent it to Repeater  
![Request](img/03-request.png)  
I copied the value of stay-logged-in cookie: `d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw`, pasted in Burp Decoder and chose Decode as `Base64`  
![Stay-logged-in cookie](img/04-stay-logged-in.png)  
Then, username and a string of characters were retrieved   
![String](img/05-string.png)  
I accessed the CrackStation website, pasted the hash, and clicked **Crack Hashes**    
**NOTES**: Because this lab was created for studying, we can use web online to crack private data. However, we should use offline open-source software like **Hashcat** to submit sensitive data   
After cracking, the result showed the type of hash and the value of password  
![Cracking](img/06-cracking.png)  

### 2. Find the correct password  
In Burp Repeater, I changed the `id` parameter from `wiener` to `carlos` and deleted the value of session cookie `ryYwggwcS7IbbFAL5916tNSQ8Yn0BEFi` to ensure that the application relied on the `stay-logged-in` cookie for authentication. 
I sent the modified request to Burp Intruder to brute force the password  
I selected the value of **stay-logged-in** cookie `stay-logged-in=§d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw§` and clicked **Add §**  
I chose Sniper attack because there was only 1 payload  
For the payload configuration:  
Payload type: `Simple list`    
I copied and pasted the list of **candidate passwords**  
Payload processing: I added `Hash: MD5`, `Add Prefix: carlos:`, `Base64-encode`.   
Payload processing rules were applied in the following order:  
1. Hash: MD5 – Hash each candidate password using MD5.  
2. Add Prefix: `carlos:` – Prepend Carlos's username to the generated hash.  
3. Base64-encode – Encode the resulting `username:hash` string using Base64.  
This generated payloads in the format:  
`Base64(carlos:MD5(password))`

![Payload](img/07-payload.png)  
After sending the attack, just 1 response got status **200**, while the others got status **302**  
The 200 response indicated that the application successfully authenticated the user using the generated `stay-logged-in` cookie and displayed Carlos's account page. The other responses returned 302 because the application redirected unauthenticated requests.  
Therefore, the payload associated with the 200 response contained the correct password hash for Carlos.  
![Intruder attack](img/08-attack.png)  

I returned to the lab page and the lab was solved  
![Lab solved](img/09-lab-solved.png)  
