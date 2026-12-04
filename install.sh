#!/data/data/com.termux/files/usr/bin/bash

TPLAY_BUILD_NAME="build-tplay"
TPLAY_DEB_NAME="tplay.deb"

while [ $# -gt 0 ]; do
    case "$1" in
        -b|--build-folder-name)
            if [ -z "$2" ] || [[ "$2" == -* ]]; then
                echo "Erro: informe o nome da pasta."
                exit 1
            fi

            TPLAY_BUILD_NAME="$2"
            shift 2
            ;;

        -d|--deb-output-name)
            if [ -z "$2" ] || [[ "$2" == -* ]]; then
                echo "Erro: informe o nome do arquivo DEB."
                exit 1
            fi

            TPLAY_DEB_NAME="$2"
            shift 2
            ;;

        *)
            echo "Erro: argumento desconhecido: $1"
            exit 1
            ;;
    esac
done

# Criar pasta de construção
if [ -d "$TPLAY_BUILD_NAME" ]; then
    echo "Pasta de construção existe."
else
    mkdir -p "$TPLAY_BUILD_NAME"
fi

# Copiar arquivos
cp -r DEBIAN data "$TPLAY_BUILD_NAME/"

# Construir pacote
dpkg-deb --build "$TPLAY_BUILD_NAME" "$TPLAY_DEB_NAME" || exit 1

# Perguntar sobre instalação
read -r -p "Você quer instalar o deb agora? [y/N] " choice

case "$choice" in
    [Yy]|[Yy][Ee][Ss])
        echo "Installing TPlay..."
        apt install "./$TPLAY_DEB_NAME"
        ;;
    *)
        echo "Pulando instalação..."
        ;;
esac
