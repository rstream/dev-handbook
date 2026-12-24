# Wild Cat 5 - Create sysop

[← back](./index.md)

This will allow to register a Sysop user.  
This user would be able to manage other users (change their profiles).

## Enable "Sysop" as a default profile for new users

Start `wcConfig`:
* Select `System security`
* Set `Newuser security profile` to `Sysop`

## Register a new user

Start `wcLocal` and register a new user.  
His profile would be `sysop`.

## Set back default profile to "New User"

Start `wcConfig`:
* Select `System security`
* Set `Newuser security profile` to `New User`
