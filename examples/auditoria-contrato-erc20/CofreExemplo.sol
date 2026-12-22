// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title CofreExemplo
/// @notice Contrato EDUCACIONAL com vulnerabilidades DIDÁTICAS marcadas.
/// @dev NÃO implantar em testnet pública nem em mainnet. Uso exclusivo de estudo
///      com o comando /auditar-solidity.
contract CofreExemplo {
    string public constant nome = "Cofre Exemplo Didatico";
    string public constant simbolo = "CFXD";
    uint8 public constant decimais = 18;

    address public dono;
    uint256 public suprimentoTotal;
    uint256 public taxasAcumuladas;
    bool public pausado;

    mapping(address => uint256) public saldos;
    mapping(address => mapping(address => uint256)) public permissoes;

    event Transferencia(address indexed de, address indexed para, uint256 valor);
    event Deposito(address indexed conta, uint256 valor);
    event Saque(address indexed conta, uint256 valor);

    constructor() {
        dono = msg.sender;
    }

    modifier quandoNaoPausado() {
        require(!pausado, "pausado");
        _;
    }

    /// @notice VULNERABILIDADE DIDATICA V-01: autenticacao por tx.origin.
    /// Um contrato intermediario pode induzir o dono a chamar esta funcao.
    function pausar() external {
        require(tx.origin == dono, "apenas dono");
        pausado = true;
    }

    /// @notice VULNERABILIDADE DIDATICA V-02: mint sem controle de acesso.
    /// Qualquer endereco pode aumentar o proprio saldo e o suprimento.
    function emitir(address para, uint256 valor) external quandoNaoPausado {
        require(para != address(0), "destino zero");
        saldos[para] += valor;
        suprimentoTotal += valor;
        emit Transferencia(address(0), para, valor);
    }

    function transferir(address para, uint256 valor) external quandoNaoPausado returns (bool) {
        require(para != address(0), "destino zero");
        require(saldos[msg.sender] >= valor, "saldo insuficiente");
        saldos[msg.sender] -= valor;
        saldos[para] += valor;
        emit Transferencia(msg.sender, para, valor);
        return true;
    }

    function aprovar(address gastador, uint256 valor) external returns (bool) {
        permissoes[msg.sender][gastador] = valor;
        return true;
    }

    /// @notice Deposito simples em ether, apenas para o fluxo do cofre.
    function depositar() external payable quandoNaoPausado {
        saldos[msg.sender] += msg.value;
        emit Deposito(msg.sender, msg.value);
    }

    /// @notice VULNERABILIDADE DIDATICA V-03: reentrancia.
    /// O ether e enviado ANTES de zerar o saldo, permitindo reentrada em receive/fallback.
    function sacar(uint256 valor) external quandoNaoPausado {
        require(saldos[msg.sender] >= valor, "saldo insuficiente");
        (bool ok, ) = msg.sender.call{value: valor}("");
        require(ok, "falha no envio");
        saldos[msg.sender] -= valor;
        emit Saque(msg.sender, valor);
    }

    /// @notice VULNERABILIDADE DIDATICA V-04: retirada de taxas sem onlyOwner.
    function sacarTaxas(address payable destino) external {
        uint256 valor = taxasAcumuladas;
        taxasAcumuladas = 0;
        (bool ok, ) = destino.call{value: valor}("");
        require(ok, "falha no envio");
    }

    /// @notice VULNERABILIDADE DIDATICA V-05: overflow proposital em unchecked.
    /// Em 0.8+, o bloco unchecked desliga a checagem automatica.
    function creditarSemChecagem(address conta, uint256 valor) external {
        unchecked {
            saldos[conta] = saldos[conta] + valor;
            suprimentoTotal = suprimentoTotal + valor;
        }
    }

    /// @notice VULNERABILIDADE DIDATICA V-06: preco interno fixo, sem oraculo nem heartbeat.
    /// Um token RWA nao pode depender de constante magica para valorar o lastro.
    function valorLastroEmReais() external pure returns (uint256) {
        return 1;
    }

    receive() external payable {
        taxasAcumuladas += msg.value;
    }
}
