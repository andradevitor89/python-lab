"""Yelum-specific dataclasses for insurance requests.

This module contains dataclasses specific to the Yelum insurance system,
inheriting from common base classes and adding Yelum-specific fields.
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any
import json

from common_dataclasses import (
    CoberturasApolice, ApoliceYelum, RegistroNacionalSinistro, VeiculoTerceiroBase,
    VeiculoSeguradoBase, AvisoSeguradoBase, AvisoTerceiroBase, OficinaSeguradoBase,
    OficinaTerceiroBase, CondutorBase,
    Avaria, Endosso, Cobertura, LaudoVistoriaPreviaSegurado, Segurado, Veiculo
)

__all__ = [
    'VeiculoSegurado', 'VeiculoTerceiro', 'AvisoSegurado', 'AvisoTerceiro',
    'OficinaSegurado', 'OficinaTerceiro', 'Condutor', 'YelumRequest'
]


# Dataclasses específicas para Yelum

@dataclass
class VeiculoSegurado(VeiculoSeguradoBase):
    """Veículo segurado específico para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        LaudosVistoriaPreviaSegurado: Lista de laudos de vistoria prévia
        Cambio: Tipo de câmbio
        Caracteristica: Características do veículo
        Carga: Capacidade de carga
        CategoriaFipe: Categoria na tabela FIPE
        CavalosMotor: Potência do motor em cavalos
        CilindradaMotor: Cilindrada do motor
        QuantidadePassageiros: Quantidade de passageiros
        QuantidadePortas: Quantidade de portas
        Combustivel: Tipo de combustível
    """
    LaudosVistoriaPreviaSegurado: List[LaudoVistoriaPreviaSegurado]
    Cambio: str
    Caracteristica: str
    Carga: int
    CategoriaFipe: str
    CavalosMotor: int
    CilindradaMotor: int
    QuantidadePassageiros: int
    QuantidadePortas: int
    Combustivel: str


@dataclass
class VeiculoTerceiro(VeiculoTerceiroBase):
    """Veículo terceiro específico para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        Cambio: Tipo de câmbio
        Caracteristica: Características do veículo
        Carga: Capacidade de carga
        CategoriaFipe: Categoria na tabela FIPE
        CavalosMotor: Potência do motor em cavalos
        CilindradaMotor: Cilindrada do motor
        QuantidadePassageiros: Quantidade de passageiros
        QuantidadePortas: Quantidade de portas
        Combustivel: Tipo de combustível
    """
    Cambio: Optional[str]
    Caracteristica: Optional[str]
    Carga: int
    CategoriaFipe: Optional[str]
    CavalosMotor: int
    CilindradaMotor: int
    QuantidadePassageiros: int
    QuantidadePortas: int
    Combustivel: Optional[str]


@dataclass
class AvisoSegurado(AvisoSeguradoBase):
    """Aviso segurado específico para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        CodigoOrgaoEmissor: Código do órgão emissor
        CodigoRegional: Código regional
        DescricaoLocalOcorrencia: Descrição do local da ocorrência
        UfOcorrencia: UF da ocorrência
        NomeBairroOcorrencia: Nome do bairro da ocorrência
        CepOcorrencia: CEP da ocorrência
        IndicadorOptouDescontoFranquia: Indica se optou por desconto de franquia
        TipoBeneficio: Tipo de benefício
        TipoGuincho: Tipo de guincho
        NomeCidadeOcorrencia: Nome da cidade da ocorrência
    """
    CodigoOrgaoEmissor: int
    CodigoRegional: str
    DescricaoLocalOcorrencia: str
    UfOcorrencia: str
    NomeBairroOcorrencia: str
    CepOcorrencia: int
    IndicadorOptouDescontoFranquia: bool
    TipoBeneficio: int
    TipoGuincho: int
    NomeCidadeOcorrencia: str


@dataclass
class AvisoTerceiro(AvisoTerceiroBase):
    """Aviso terceiro específico para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        CodigoOrgaoEmissor: Código do órgão emissor
        CodigoRegional: Código regional
        DescricaoOcorrencia: Descrição da ocorrência
        DescricaoLocalOcorrencia: Descrição do local da ocorrência
        UfOcorrencia: UF da ocorrência
        NomeBairroOcorrencia: Nome do bairro da ocorrência
        CepOcorrencia: CEP da ocorrência
        IndicadorOptouDescontoFranquia: Indica se optou por desconto de franquia
        TipoBeneficio: Tipo de benefício
        TipoGuincho: Tipo de guincho
        NomeCidadeOcorrencia: Nome da cidade da ocorrência
    """
    CodigoOrgaoEmissor: int
    CodigoRegional: Optional[str]
    DescricaoOcorrencia: Optional[str]
    DescricaoLocalOcorrencia: Optional[str]
    UfOcorrencia: Optional[str]
    NomeBairroOcorrencia: Optional[str]
    CepOcorrencia: int
    IndicadorOptouDescontoFranquia: bool
    TipoBeneficio: int
    TipoGuincho: int
    NomeCidadeOcorrencia: Optional[str]


@dataclass
class OficinaSegurado(OficinaSeguradoBase):
    """Oficina segurado específica para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        Cep: CEP da oficina
        IndicadorFastService: Indica se é fast service
        VersaoOrcamento: Versão do orçamento
        ClassificacaoPrioridade: Classificação de prioridade
        TipoFormaPagamento: Tipo da forma de pagamento
        Indicador24H: Indica se funciona 24 horas
    """
    Cep: int
    IndicadorFastService: bool
    VersaoOrcamento: int
    ClassificacaoPrioridade: int
    TipoFormaPagamento: Optional[str]
    Indicador24H: bool


@dataclass
class OficinaTerceiro(OficinaTerceiroBase):
    """Oficina terceiro específica para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        Cep: CEP da oficina
        IndicadorFastService: Indica se é fast service
        VersaoOrcamento: Versão do orçamento
        ClassificacaoPrioridade: Classificação de prioridade
        TipoFormaPagamento: Tipo da forma de pagamento
        Indicador24H: Indica se funciona 24 horas
    """
    Cep: int
    IndicadorFastService: bool
    VersaoOrcamento: int
    ClassificacaoPrioridade: int
    TipoFormaPagamento: Optional[str]
    Indicador24H: bool


@dataclass
class Condutor(CondutorBase):
    """Condutor específico para Yelum.
    
    Herda campos comuns e adiciona campos específicos do sistema Yelum.
    
    Attributes:
        CodigoSequencial: Código sequencial
        EstadoCivil: Estado civil
        NomePrincipalApolice: Nome principal na apólice
        NomeSinistro: Nome no sinistro
        QuantidadeCpfCnpjCheckListCondutor: Quantidade de CPF/CNPJ no checklist do condutor
    """
    CodigoSequencial: int
    EstadoCivil: int
    NomePrincipalApolice: str
    NomeSinistro: str
    QuantidadeCpfCnpjCheckListCondutor: int


@dataclass
class YelumRequest:
    """Classe principal para requisições do sistema Yelum.
    
    Contém todos os dados necessários para processar uma requisição no sistema Yelum,
    incluindo informações do veículo, segurado, condutor, avisos, oficinas e apólice.
    """
    CentroLucroOcorrencia: str
    ClasseBonusSegurado: int
    CodigoCategoriaTarifaria: int
    CodigoClienteOperacionalCorretor: int
    CodigoFormaPagamento: str
    CodigoProdutoBase: str
    CodigoSeguradoraAnterior: int
    CodigoTipoMeioCobranca: str
    DataEmissao: str
    DataEmissaoEndossoSubstituicaoItem: str
    DataInicioVigenciaApolice: str
    DataNascimentoSegurado: Optional[str]
    DataNascimentoTerceiro: Optional[str]
    TipoFormaVenda: int
    IndicadorAdquiridoConcessionaria: bool
    IndicadorApoliceCancelada: bool
    IndicadorApoliceRevenda: bool
    IndicadorDispositivoAntiFurto: bool
    IndicadorElegivelVistoriaDomicilio: bool
    IndicadorItemRenovado: bool
    IndicadorPecasNovasOriginais: bool
    IndicadorRenovacaoAutomatica: bool
    IndicadorResidente17a24: bool
    IndicadorVeiculoZeroQuilometro: bool
    PercentualFatorAjuste: int
    PercentualVistoriaImagem: int
    PercentualVistoriaImagemSegurado: int
    PercentualVistoriaImagemTerceiro: int
    QuantidadeOcorrenciasTerceiro: int
    QuantidadeParcelas: int
    ScoreCreditoSegurado: int
    ScoreCreditoTerceiro: int
    ScoreCrivoInfocarPorChassiPF: int
    ScoreCrivoInfocarPorChassiPFPrimeiraConsulta: int
    ScorePersonalizadoSegurado: int
    ScorePersonalizadoTerceiro: int
    SeguradoAssumeCulpa: str
    SexoSeguradoBoaVista: Optional[str]
    SexoTerceiroBoaVista: Optional[str]
    TipoCanalVenda: int
    TipoCombustivelVeiculoApolice: str
    IndicadorTipoPrestadorInterno: bool
    IndicadorTipoPrestadorPeritoInterno: bool
    TipoRenovacao: str
    TipoUsoVeiculo: int
    TotalVistoriasSegurado: int
    TotalVistoriasTerceiro: int
    ValorFranquiaSegurado: int
    IndicadorTerceirosEnvolvidos: bool
    ValorPremioDevido: float
    DataProposta: str
    AvariasSegurado: List[Avaria]
    AvariasTerceiro: List[Avaria]
    Endossos: List[Endosso]
    Coberturas: List[Cobertura]
    VeiculoSegurado: VeiculoSegurado
    VeiculoTerceiro: VeiculoTerceiro
    AvisoSegurado: AvisoSegurado
    AvisoTerceiro: AvisoTerceiro
    OficinaSegurado: OficinaSegurado
    OficinaTerceiro: OficinaTerceiro
    Condutor: Condutor
    RegistrosNacionalSinistroSegurado: List[RegistroNacionalSinistro]
    RegistrosNacionalSinistroTerceiro: List[RegistroNacionalSinistro]
    LatitudeOcorrencia: float
    LongitudeOcorrencia: float
    LatitudeRisco: float
    LongitudeRisco: float
    NumeroOcorrencia: int
    Apolice: ApoliceYelum
    CepOficina: Optional[str]
    CepRisco: str
    IndicadorCorretorListaRestritivaTotal: bool
    DataOcorrenciaRns: str
    DataUltimaUtilizacaoAssistencia: str
    DistanciaOcorrenciaCepRisco: int
    DistanciaOficinaCepRisco: int
    DistanciaOficinaOcorrencia: int
    EstimativaBrutaSegurado: int
    IndicadorBoVitima: bool
    IndicadorCPFCNPJListaRestritivaTotal: bool
    IndicadorOcorrenciaSegurado: bool
    QtdSinistrosHistoricoRns: int
    Segurado: Segurado
    TotalOrcamentoTerceiros: int
    ValorOrcamento: int
    Veiculo: Veiculo

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'YelumRequest':
        """Create a YelumRequest instance from a dictionary.
        
        Properly converts nested objects and validates required fields.
        
        Args:
            data: Dictionary containing the request data
            
        Returns:
            YelumRequest instance with properly converted nested objects
            
        Raises:
            KeyError: If required fields are missing
            ValueError: If data validation fails
        """
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")
            
        # Make a copy to avoid modifying the original data
        data = data.copy()
        
        # Convert nested dictionaries to dataclass instances
        # Convert AvariasSegurado
        data['AvariasSegurado'] = [Avaria(**avaria) for avaria in data['AvariasSegurado']]
        
        # Convert AvariasTerceiro
        data['AvariasTerceiro'] = [Avaria(**avaria) for avaria in data['AvariasTerceiro']]
        
        # Convert Endossos
        data['Endossos'] = [Endosso(**endosso) for endosso in data['Endossos']]
        
        # Convert Coberturas
        data['Coberturas'] = [Cobertura(**cobertura) for cobertura in data['Coberturas']]
        
        # Convert VeiculoSegurado
        veiculo_segurado_data = data['VeiculoSegurado'].copy()
        veiculo_segurado_data['LaudosVistoriaPreviaSegurado'] = [
            LaudoVistoriaPreviaSegurado(**laudo) 
            for laudo in veiculo_segurado_data['LaudosVistoriaPreviaSegurado']
        ]
        data['VeiculoSegurado'] = VeiculoSegurado(**veiculo_segurado_data)
        
        # Convert VeiculoTerceiro
        data['VeiculoTerceiro'] = VeiculoTerceiro(**data['VeiculoTerceiro'])
        
        # Convert AvisoSegurado
        data['AvisoSegurado'] = AvisoSegurado(**data['AvisoSegurado'])
        
        # Convert AvisoTerceiro
        data['AvisoTerceiro'] = AvisoTerceiro(**data['AvisoTerceiro'])
        
        # Convert OficinaSegurado
        data['OficinaSegurado'] = OficinaSegurado(**data['OficinaSegurado'])
        
        # Convert OficinaTerceiro
        data['OficinaTerceiro'] = OficinaTerceiro(**data['OficinaTerceiro'])
        
        # Convert Condutor
        data['Condutor'] = Condutor(**data['Condutor'])
        
        # Convert RegistrosNacionalSinistroSegurado
        data['RegistrosNacionalSinistroSegurado'] = [
            RegistroNacionalSinistro(**registro) 
            for registro in data['RegistrosNacionalSinistroSegurado']
        ]
        
        # Convert RegistrosNacionalSinistroTerceiro
        data['RegistrosNacionalSinistroTerceiro'] = [
            RegistroNacionalSinistro(**registro) 
            for registro in data['RegistrosNacionalSinistroTerceiro']
        ]
        
        # Convert Apolice
        apolice_data = data['Apolice'].copy()
        coberturas_data = apolice_data['Coberturas']
        apolice_data['Coberturas'] = CoberturasApolice(**coberturas_data)
        data['Apolice'] = ApoliceYelum(**apolice_data)
        
        # Convert Segurado
        data['Segurado'] = Segurado(**data['Segurado'])
        
        # Convert Veiculo
        data['Veiculo'] = Veiculo(**data['Veiculo'])
        
        return cls(**data)

    @classmethod
    def from_json_file(cls, json_file_path: str) -> 'YelumRequest':
        """Create a YelumRequest instance from a JSON file.
        
        Args:
            json_file_path: Path to the JSON file
            
        Returns:
            YelumRequest instance
            
        Raises:
            FileNotFoundError: If the JSON file is not found
            json.JSONDecodeError: If the JSON file is invalid
            ValueError: If data validation fails
        """
        try:
            with open(json_file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            return cls.from_dict(data)
        except FileNotFoundError:
            raise FileNotFoundError(f"JSON file not found: {json_file_path}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON in file {json_file_path}: {e.msg}", e.doc, e.pos)
