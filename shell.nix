{
  pkgs ? import <nixpkgs> { },
}:
pkgs.mkShell {
  packages = with pkgs; [
    (python3.withPackages (
      ps: with ps; [
        python-lsp-server
        streamlit

        pip
        flake8
        pytest
				httpx # For fastapi testing
				pydantic

        fastapi
        fastapi-cli

				python-multipart
      ]
    ))

    pyright
    ruff

		ollama

    dockerfile-language-server
    docker-compose-language-service

		yamlfmt
		yaml-language-server

    bruno
  ];

  shellHook = ''
    		exec zsh
    	'';
}
