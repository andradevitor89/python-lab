"""Common dataclasses for insurance systems.

This module contains base classes and common structures that can be reused
between different insurance systems like HDI and Yelum.
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any

__all__ = [
    'CoberturasApolice', 'Apolice', 'ApoliceHDI', 'ApoliceYelum',
    'VeiculoTerceiroBase', 'VeiculoSeguradoBase', 'AvisoSeguradoBase',
    'AvisoTerceiroBase', 'OficinaSeguradoBase', 'OficinaTerceiroBase',
    'CondutorBase', 'RegistroNacionalSinistro', 'Avaria', 'Endosso',
    'Cobertura', 'LaudoVistoriaPreviaSegurado', 'LaudoSegurado',
    'Segurado', 'Veiculo'
]


# Classes comuns que podem ser reutilizadas entre HDI e Yelum

@dataclass
class CoberturasApolice:
    """Estrutura comum de coberturas de apólice.
    
    Attributes:
        Basica: Dados da cobertura básica
        RcfDanosMateriais: Dados da cobertura RCF para danos materiais
        ValorTotalIS: Valor total do imposto sobre serviços
    """
    Basica: Dict[str, Any]
    RcfDanosMateriais: Dict[str, Any]
    ValorTotalIS: int


@dataclass
class Apolice:
    """Estrutura comum de apólice.
    
    Attributes:
        Coberturas: Informações das coberturas da apólice
        CodigoRamoContrato: Código do ramo do contrato
        DataFimVigencia: Data de fim da vigência
        TipoUtilizacaoVeiculoParticular: Indica se é uso particular
    """
    Coberturas: CoberturasApolice
    CodigoRamoContrato: int
    DataFimVigencia: str
    TipoUtilizacaoVeiculoParticular: bool


@dataclass
class ApoliceHDI:
    """Estrutura de apólice específica para HDI.
    
    Attributes:
        Coberturas: Informações das coberturas da apólice
        CodigoRamoContrato: Código do ramo do contrato
        DataInicioVigencia: Data de início da vigência
        DataFimVigencia: Data de fim da vigência
        TipoUtilizacaoVeiculoParticular: Indica se é uso particular
    """
    Coberturas: CoberturasApolice
    CodigoRamoContrato: int
    DataInicioVigencia: str
    DataFimVigencia: str
    TipoUtilizacaoVeiculoParticular: bool


@dataclass
class ApoliceYelum:
    """Estrutura de apólice específica para Yelum.
    
    Attributes:
        Coberturas: Informações das coberturas da apólice
        CodigoRamoContrato: Código do ramo do contrato
        DataFimVigencia: Data de fim da vigência
        IndicadorApoliceRenovadaAposOcorrencia: Indica se foi renovada após ocorrência
        TipoUtilizacaoVeiculoParticular: Indica se é uso particular
        DataPrimeiraEmissao: Data da primeira emissão
    """
    Coberturas: CoberturasApolice
    CodigoRamoContrato: int
    DataFimVigencia: str
    IndicadorApoliceRenovadaAposOcorrencia: bool
    TipoUtilizacaoVeiculoParticular: bool
    DataPrimeiraEmissao: str


# Classes comuns mais simples - apenas para estruturas que são realmente idênticas

@dataclass
class VeiculoTerceiroBase:
    """Classe base comum para veículo terceiro.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        AnoFabricacao: Ano de fabricação do veículo
        AnoModelo: Ano do modelo do veículo
        Configuracao: Configuração do veículo
        Importacao: Informação sobre importação
        Marca: Marca do veículo
        Porte: Porte do veículo
        ValorVeiculoFipe: Valor do veículo na tabela FIPE
        DescricaoModelo: Descrição do modelo
    """
    AnoFabricacao: int
    AnoModelo: int
    Configuracao: Optional[str]
    Importacao: Optional[str]
    Marca: Optional[str]
    Porte: Optional[str]
    ValorVeiculoFipe: int
    DescricaoModelo: Optional[str]


@dataclass
class VeiculoSeguradoBase:
    """Classe base comum para veículo segurado.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        AnoFabricacao: Ano de fabricação do veículo
        AnoModelo: Ano do modelo do veículo
        Configuracao: Configuração do veículo
        Importacao: Informação sobre importação
        Marca: Marca do veículo
        Porte: Porte do veículo
        ValorVeiculoFipe: Valor do veículo na tabela FIPE
        DescricaoModelo: Descrição do modelo
    """
    AnoFabricacao: int
    AnoModelo: int
    Configuracao: str
    Importacao: str
    Marca: str
    Porte: str
    ValorVeiculoFipe: int
    DescricaoModelo: str


@dataclass
class AvisoSeguradoBase:
    """Classe base comum para aviso segurado.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        CanalAbertura: Canal de abertura do aviso
        CodigoEvento: Código do evento
        CodigoTipoPessoaReclamante: Código do tipo de pessoa reclamante
        DataAberturaAviso: Data de abertura do aviso
        DataOcorrencia: Data da ocorrência
        DescricaoOcorrencia: Descrição da ocorrência
        IndicadorBoletimOcorrencia: Indica se possui boletim de ocorrência
        IndicadorOutrosDanos: Indica se possui outros danos
        IndicadorPossuiVitimaLesionada: Indica se possui vítima lesionada
        IndicadorPossuiVitimaOcorrencia: Indica se possui vítima na ocorrência
        IndicadorUsoGuincho: Indica se usou guincho
        IndicadorVeiculoNaOficina: Indica se veículo está na oficina
    """
    CanalAbertura: str
    CodigoEvento: int
    CodigoTipoPessoaReclamante: int
    DataAberturaAviso: str
    DataOcorrencia: str
    DescricaoOcorrencia: str
    IndicadorBoletimOcorrencia: bool
    IndicadorOutrosDanos: bool
    IndicadorPossuiVitimaLesionada: bool
    IndicadorPossuiVitimaOcorrencia: bool
    IndicadorUsoGuincho: bool
    IndicadorVeiculoNaOficina: bool


@dataclass
class AvisoTerceiroBase:
    """Classe base comum para aviso terceiro.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        CanalAbertura: Canal de abertura do aviso
        CodigoEvento: Código do evento
        CodigoTipoPessoaReclamante: Código do tipo de pessoa reclamante
        DataAberturaAviso: Data de abertura do aviso
        DataOcorrencia: Data da ocorrência
        IndicadorBoletimOcorrencia: Indica se possui boletim de ocorrência
        IndicadorOutrosDanos: Indica se possui outros danos
        IndicadorPossuiVitimaLesionada: Indica se possui vítima lesionada
        IndicadorPossuiVitimaOcorrencia: Indica se possui vítima na ocorrência
        IndicadorUsoGuincho: Indica se usou guincho
        IndicadorVeiculoNaOficina: Indica se veículo está na oficina
    """
    CanalAbertura: Optional[str]
    CodigoEvento: int
    CodigoTipoPessoaReclamante: int
    DataAberturaAviso: Optional[str]
    DataOcorrencia: Optional[str]
    IndicadorBoletimOcorrencia: bool
    IndicadorOutrosDanos: bool
    IndicadorPossuiVitimaLesionada: bool
    IndicadorPossuiVitimaOcorrencia: bool
    IndicadorUsoGuincho: bool
    IndicadorVeiculoNaOficina: bool


@dataclass
class OficinaSeguradoBase:
    """Classe base comum para oficina segurado.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        Codigo: Código da oficina
        Valor: Valor da oficina
        ValorLiquidoEstimativaComplementar: Valor líquido da estimativa complementar
        ValorLiquidoEstimativaFornecimentoPecas: Valor líquido da estimativa de fornecimento de peças
    """
    Codigo: int
    Valor: int
    ValorLiquidoEstimativaComplementar: int
    ValorLiquidoEstimativaFornecimentoPecas: int


@dataclass
class OficinaTerceiroBase:
    """Classe base comum para oficina terceiro.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        Codigo: Código da oficina
        Valor: Valor da oficina
        ValorLiquidoEstimativaComplementar: Valor líquido da estimativa complementar
        ValorLiquidoEstimativaFornecimentoPecas: Valor líquido da estimativa de fornecimento de peças
    """
    Codigo: int
    Valor: int
    ValorLiquidoEstimativaComplementar: int
    ValorLiquidoEstimativaFornecimentoPecas: int


@dataclass
class CondutorBase:
    """Classe base comum para condutor.
    
    Contém apenas campos compartilhados entre HDI e Yelum.
    
    Attributes:
        DataNascimento: Data de nascimento do condutor
        IndicadorSegurado: Indica se é segurado
        Sexo: Sexo do condutor
        Tipo: Tipo do condutor
        IndicadorCondutorSinistroPossuiCotacao: Indica se possui cotação
        IndicadorCondutorSinistroIgualCondutorPrincipal: Indica se é igual ao condutor principal
        IndicadorCondutorSinistroMenor25Anos: Indica se é menor de 25 anos
    """
    DataNascimento: str
    IndicadorSegurado: bool
    Sexo: str
    Tipo: int
    IndicadorCondutorSinistroPossuiCotacao: bool
    IndicadorCondutorSinistroIgualCondutorPrincipal: bool
    IndicadorCondutorSinistroMenor25Anos: bool


@dataclass
class RegistroNacionalSinistro:
    """Estrutura comum para registros nacionais de sinistro.
    
    Attributes:
        DataOcorrencia: Data da ocorrência
        TipoIndenizacao: Tipo de indenização
    """
    DataOcorrencia: str
    TipoIndenizacao: int


# Classes específicas que não são comuns

@dataclass
class Avaria:
    """Estrutura específica do Yelum para avarias.
    
    Attributes:
        CodigoAvaria: Código da avaria
        CodigoLocal: Código do local
    """
    CodigoAvaria: int
    CodigoLocal: int


@dataclass
class Endosso:
    """Estrutura específica do Yelum para endossos.
    
    Attributes:
        CodigoEmissao: Código de emissão
        CodigoStatusEmissao: Código do status de emissão
        NumeroEndosso: Número do endosso
        TipoMotivoEndosso: Tipo do motivo do endosso
        TipoFormaPagamento: Tipo da forma de pagamento
        CodigoFormaPagamento: Código da forma de pagamento
    """
    CodigoEmissao: int
    CodigoStatusEmissao: int
    NumeroEndosso: int
    TipoMotivoEndosso: int
    TipoFormaPagamento: str
    CodigoFormaPagamento: str


@dataclass
class Cobertura:
    """Estrutura específica do Yelum para coberturas.
    
    Attributes:
        CodigoCobertura: Código da cobertura
        ValorCobertura: Valor da cobertura
        CodigoVerba: Código da verba
    """
    CodigoCobertura: str
    ValorCobertura: int
    CodigoVerba: str


@dataclass
class LaudoVistoriaPreviaSegurado:
    """Estrutura específica do Yelum para laudos de vistoria prévia.
    
    Attributes:
        CodigoMotivoVistoria: Código do motivo da vistoria
        CodigoParecerVistoria: Código do parecer da vistoria
        IndicadorDispensa: Indica se há dispensa
    """
    CodigoMotivoVistoria: int
    CodigoParecerVistoria: int
    IndicadorDispensa: bool


@dataclass
class LaudoSegurado:
    """Estrutura específica do HDI para laudos de segurado.
    
    Attributes:
        IdVersaoLaudo: ID da versão do laudo
        ValorBrutoCustoLaudo: Valor bruto do custo do laudo
        ValorCustoOficina: Valor do custo da oficina
        ValorCustoPeca: Valor do custo da peça
        ValorLiqCustoLaudo: Valor líquido do custo do laudo
    """
    IdVersaoLaudo: int
    ValorBrutoCustoLaudo: int
    ValorCustoOficina: int
    ValorCustoPeca: int
    ValorLiqCustoLaudo: int


@dataclass
class Segurado:
    """Estrutura específica do Yelum para segurado.
    
    Attributes:
        QuantidadeCpfCnpjCheckListSegurado: Quantidade de CPF/CNPJ no checklist do segurado
        IndicadorConstatacaoDanosOcrSegurado: Indica constatação de danos OCR do segurado
        IndicadorPessoaFisica: Indica se é pessoa física
        PossuiVistoriaPendente: Indica se possui vistoria pendente
        QuantidadeTotalTerceirosEnvolvidos: Quantidade total de terceiros envolvidos
    """
    QuantidadeCpfCnpjCheckListSegurado: int
    IndicadorConstatacaoDanosOcrSegurado: bool
    IndicadorPessoaFisica: bool
    PossuiVistoriaPendente: bool
    QuantidadeTotalTerceirosEnvolvidos: int


@dataclass
class Veiculo:
    """Estrutura específica do Yelum para veículo.
    
    Attributes:
        QuantidadeInvestigacaoChassiCheckList: Quantidade de investigação de chassi no checklist
        DescricaoCategoriaTarifaria: Descrição da categoria tarifária
        IndicadorListaRestritivaTotal: Indica lista restritiva total
        IndicadorLeilao: Indica se é de leilão
        IndicadorMoto: Indica se é moto
        QuantidadeSinistrosRNS: Quantidade de sinistros no RNS
    """
    QuantidadeInvestigacaoChassiCheckList: int
    DescricaoCategoriaTarifaria: str
    IndicadorListaRestritivaTotal: bool
    IndicadorLeilao: bool
    IndicadorMoto: bool
    QuantidadeSinistrosRNS: int
