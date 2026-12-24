# Bash appelle cette fonction quand la commande tapée n'existe pas
command_not_found_handle() {
  /usr/local/bin/looy "$@"
}
