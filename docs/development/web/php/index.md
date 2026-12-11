# PHP development

[← back](../../../index.md)

## Installation

[Windows](../../../operating-systems/windows/dev/windows-php.md) - Install PHP for Windows  
[Linux](../../../operating-systems/linux/dev/linux-php.md) - Install PHP for Linux

## General

[Local server](php-server.md) - run local PHP server

## Syntax

### Language basics

[Types](common/php-types.md) - basic and complex types in PHP  
[Operators](common/php-operators.md) - arithmetic, comparison, logical operators  
[Conditions/loops](common/php-cond-loops.md) - loop and conditions in PHP

### Data and common helpers

[Strings](common/php-strings.md) - string basics and common operations  
[Arrays](common/php-arrays.md) - lists, associative arrays, and template data  
[Value checks](common/php-value-checks.md) - `isset()`, `empty()`, `is_*()` checks  
[Random values](common/php-random.md) - `random_int()`, `random_bytes()`, tokens  
[Password hashes](common/php-password-hashes.md) - create and verify password hashes  
[Debugging helpers](common/php-debugging.md) - `var_dump()`, `print_r()`, `error_log()`

### Templates

[Inline usage](inline/index.md) - inline PHP usage (in HTML templates)

## Network

### Requests

[\$_SERVER](requests/php-req-server.md) - request method, path, query string, and headers  
[\$_GET](requests/php-req-get.md) - GET request parameters  
[\$_POST](requests/php-req-post.md) - POST request parameters

[Sessions and login](requests/php-sessions.md) - session storage, login, and logout

### Responses

[HTTP response codes](responses/php-response-codes.md) - set status codes, return errors, and redirect

## Filesystem

[Paths](filesystem/php-paths.md) - working with file paths  

## Using PHP with Databases

### PostgreSQL

[Setup](db/php-psql-setup.md) - set up PHP + PostgreSQL  
[Simple query](db/php-psql-query.md) - simple query to PostgreSQL  
[Query parameters](db/php-psql-params.md) - prepared statements with `execute()` and `bindParam()`  
[Query results](db/php-psql-results.md) - `fetchAll()`, `fetch()`, `fetchColumn()`, and `rowCount()`  
[Create database](db/php-psql-create-db.md) - check and create PostgreSQL database  
