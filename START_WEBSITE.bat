@echo off
title AI-Powered Student Career Study System - Server
cd /d "%~dp0"
echo ==============================================================================
echo        AI-POWERED STUDENT CAREER STUDY SYSTEM
echo        Personalized Career Guidance and Study Planning Using AI and ML
echo ==============================================================================
echo [1/2] Opening application in your default web browser...
start http://127.0.0.1:5000
echo [2/2] Starting Python Flask backend server...
echo.
echo ------------------------------------------------------------------------------
echo Server is ACTIVE and running!
echo Keep this window open while using the website.
echo To STOP the server, close this window or press Ctrl+C.
echo ------------------------------------------------------------------------------
echo.
python app.py
pause
