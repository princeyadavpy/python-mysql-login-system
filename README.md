# python-mysql-login-system
# Python MySQL Login System

A simple Python program for user Registration and Login using MySQL.

## Features
- Register new users
- Check existing username
- Login with password verification
- MySQL database connectivity

## Setup
1. Install package:
   pip install mysql-connector-python

2. Create MySQL database:
   CREATE DATABASE LoginIdPass;
   USE LoginIdPass;
   CREATE TABLE users(
      username VARCHAR(255) PRIMARY KEY,
      password VARCHAR(255)
   );

## Run
python login_system.py

## Author
Prince Yadav
