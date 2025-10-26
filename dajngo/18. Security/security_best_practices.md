
# Security Best Practices

Django provides a number of features to help you secure your applications. Here are a few of the most important ones:

*   **Cross-site scripting (XSS) protection:** Django’s template system automatically escapes all variables, which helps to protect you from XSS attacks.
*   **Cross-site request forgery (CSRF) protection:** Django provides a `CsrfViewMiddleware` that you can use to protect your applications from CSRF attacks.
*   **SQL injection protection:** Django’s querysets are protected from SQL injection because the query’s parameters are quoted by the underlying database driver.
*   **Clickjacking protection:** Django provides a `XFrameOptionsMiddleware` that you can use to protect your applications from clickjacking attacks.

In addition to these features, you should also follow these security best practices:

*   **Keep your Django installation up to date:** New security vulnerabilities are discovered all the time, so it’s important to keep your Django installation up to date.
*   **Use strong passwords:** Use strong passwords for your database, your admin account, and any other accounts that have access to your application.
*   **Don’t run your application in debug mode in production:** When you run your application in debug mode, Django displays detailed error pages that can reveal sensitive information about your application.
*   **Use HTTPS:** Use HTTPS to encrypt all traffic between your application and the user’s browser.
