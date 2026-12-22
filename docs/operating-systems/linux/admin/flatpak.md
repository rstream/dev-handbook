# Flatpak

## Installation

> Note: may be pre-installed with your Linux distro, so check version first:
> ```shell
> zypper info flatpak
> flatpak --version
> ```

Install:
```shell
sudo zypper install flatpak
```

## Usage

### Add repository

By default, no repositories are added, so flatpak search would bring no results.

Add main repo - `Flathub`:
```shell
sudo flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
```

### Search for the package

```shell
flatpak search pgadmin
```

output will look like:
```text
Name          Description                                       Application ID           Version     Branch    Remotes
pgAdmin 4     Admin and development platform for PostgreSQL     org.pgadmin.pgadmin4     9.20        stable    flathub
```

### Install package

```shell
flatpak install flathub org.pgadmin.pgadmin4
```

### List installed packages

All packages:
```shell
flatpak list
```

Only apps:
```shell
flatpak list --app
```

Info about installed package:
```shell
flatpak info org.pgadmin.pgadmin4
```

### Update packages

Check for updates:
```shell
flatpak remote-ls --updates
```

Update all installed packages:
```shell
flatpak update
```

Update a specific package:
```shell
flatpak update org.pgadmin.pgadmin4
```

### Remove package

Remove a specific package:
```shell
flatpak uninstall org.pgadmin.pgadmin4
```

Update a package with its local data:
```shell
flatpak uninstall --delete-data org.pgadmin.pgadmin4
```

Update unused dependencies:
```shell
flatpak uninstall --unused
```

### Run application

```shell
flatpak run org.pgadmin.pgadmin4
```
