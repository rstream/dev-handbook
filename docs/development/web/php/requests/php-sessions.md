# Sessions and login in PHP

[← back](../index.md)

HTTP requests are independent. A session lets an application remember data, such as a logged-in user's name, between requests.

## How sessions work

PHP stores session data on the server. By default, it is stored in files; the location depends on `session.save_path`. Other storage options can also be configured.

The browser normally stores a session ID in a cookie (usually named `PHPSESSID`) and sends it with each request. PHP uses this ID to find the session data and makes it available in `$_SESSION`.

## Start a session and log in

Call `session_start()` before sending HTML or any other output. After checking the user's credentials, save a value in `$_SESSION`:

```php
<?php
session_start();

// Check the user's credentials first.
// After a successful check:
session_regenerate_id(true);
$_SESSION['username'] = 'Alice';
```

Changing the session ID after login helps protect the session. Do not store passwords in `$_SESSION`.

## Check login

Call `session_start()` on each page that needs the session. Then check the saved value:

```php
<?php
session_start();

if (isset($_SESSION['username'])) {
    echo 'Logged in as ' . htmlspecialchars($_SESSION['username']);
} else {
    echo 'Not logged in';
}
```

## Log out

Start the session, clear its data, remove the session cookie and destroy the session:

```php
<?php
session_start();

$_SESSION = [];

if (ini_get('session.use_cookies')) {
    $params = session_get_cookie_params();
    setcookie(session_name(), '', [
        'expires' => time() - 3600,
        'path' => $params['path'],
        'domain' => $params['domain'],
        'secure' => $params['secure'],
        'httponly' => $params['httponly'],
        'samesite' => $params['samesite'],
    ]);
}

session_destroy();
```

Use a POST request protected by a CSRF token to trigger logout.
