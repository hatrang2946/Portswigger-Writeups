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
### Root Cause  
Password reset functionality should ensure that the password reset request is securely associated with the account that initiated it.  
In this lab, the application contains a logic flaw in its password reset process. The username parameter in the password reset request can be modified without properly verifying that the requested account matches the account associated with the reset token.  
As a result, an attacker can initiate a password reset for their own account, obtain a valid reset link, and modify the username parameter to reset another user's password.  
## Steps  
### 1. Establish a baseline  
Firstly, I accessed **My account** and chose **Forgot password**  
I entered `wiener` in the username field and **Submit**  
I clicked `Email client` to access **Exploit Server**  
In exploit server, a password reset link was displayed and we had to follow the link to reset the password  
![Link to reset the password](img/03-exploit-server.png)  
After following the link, I entered `password` as new password for **wiener** user

### 2. Reset password for **carlos** user  
In Burp Suite, I intercepted the password reset request generated after following the reset link for the wiener account and sent it to Burp Repeater  
![Request](img/04-request.png)  
In Burp Repeater, I replaced the value of username from `wiener` to `carlos`  
![Modify username](img/05-username.png)
I sent the modified request  
The response returned status `302 Found`. This indicated that the request had been redirected  
I then verified the password reset by logging in to Carlos's account with the new password.  

### 3. Sign in **carlos** user with new password  
I returned the lab page and clicked **My account**  
I entered the credentials:  
`username: carlos`  
`password: password`  
I successfully logged in as **carlos** user  

And the lab was solved  
![Lab solved](img/06-lab-solved.png)  


