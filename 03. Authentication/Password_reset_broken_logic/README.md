# Write-up: Password reset broken logic  
![Homepage](img/01-homepage.png)  
Lab-link: https://portswigger.net/web-security/authentication/other-mechanisms/lab-password-reset-broken-logic  
Difficulty: Apprentice  
Status: Solved  

## Lab description:   
![Lab description](img/02-lab-description.png)  

## Objectives  
Reset `Carlos's password` and access his `My account` page   

## Background    
### Why this lab could be solved  

## Steps  
### 1. Establish a baseline  
Firstly, I accessed **My account** and chose **Forgot password**  
I entered `wiener` into the box and **Submit**  
I clicked `Email client` to access **Exploit Server**  
In exploit server, a link was shown and we had to follow the link to reset the password  
![Link to reset the password](img/03-exploit-server.png)  
After following the link, I entered `password` as new password for **wiener** user

### 2. Reset password for **carlos** user  
In Burp Suite, I intercepted this HTTP request and sent it to Burp Repeater  
![Request](img/04-request.png)  
In Burp Repeater, I replaced the value of username from `wiener` to `carlos`  
![Modify username](img/05-username.png)
I sent the modified request  
The response returned status `302 Found`  
This indicated that **carlos`s password** had been changed  

### 3. Sign in **carlos** user with new password  
I returned the lab page and clicked **My account**  
I entered the account:  
`username: carlos`  
`password: password`  
I signed in successfully  

And the lab was solved  
![Lab solved](img/06-lab-solved.png)  

