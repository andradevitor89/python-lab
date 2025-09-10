from dataclasses import dataclass
from typing import List, Optional, Union, Dict, Any
from datetime import datetime
import json


@dataclass
class Avaria:
    CodigoAvaria: int
    CodigoLocal: int


@dataclass
class Endosso:
    CodigoEmissao: int
    CodigoStatusEmissao: int
    NumeroEndosso: int
    TipoMotivoEndosso: int
    TipoFormaPagamento: str
    CodigoFormaPagamento: str


@dataclass
class Cobertura:
    CodigoCobertura: str
    ValorCobertura: int
    CodigoVerba: str


@dataclass
class LaudoVistoriaPreviaSegurado:
    CodigoMotivoVistoria: int
    CodigoParecerVistoria: int
    IndicadorDispensa: bool


@dataclass
class VeiculoSegurado:
    LaudosVistoriaPreviaSegurado: List[LaudoVistoriaPreviaSegurado]
    AnoFabricacao: int
    AnoModelo: int
    Cambio: str
    Caracteristica: str
    Carga: int
    CategoriaFipe: str
    CavalosMotor: int
    CilindradaMotor: int
    Configuracao: str
    Importacao: str
    Marca: str
    Porte: str
    QuantidadePassageiros: int
    QuantidadePortas: int
    ValorVeiculoFipe: int
    DescricaoModelo: str
    Combustivel: str


@dataclass
class VeiculoTerceiro:
    AnoFabricacao: int
    AnoModelo: int
    Cambio: Optional[str]
    Caracteristica: Optional[str]
    Carga: int
    CategoriaFipe: Optional[str]
    CavalosMotor: int
    CilindradaMotor: int
    Configuracao: Optional[str]
    Importacao: Optional[str]
    Marca: Optional[str]
    Porte: Optional[str]
    QuantidadePassageiros: int
    QuantidadePortas: int
    ValorVeiculoFipe: int
    DescricaoModelo: Optional[str]
    Combustivel: Optional[str]


@dataclass
class AvisoSegurado:
    CanalAbertura: str
    CodigoEvento: int
    CodigoOrgaoEmissor: int
    CodigoRegional: str
    CodigoTipoPessoaReclamante: int
    DataAberturaAviso: str
    DataOcorrencia: str
    DescricaoOcorrencia: str
    DescricaoLocalOcorrencia: str
    UfOcorrencia: str
    NomeBairroOcorrencia: str
    CepOcorrencia: int
    IndicadorBoletimOcorrencia: bool
    IndicadorOptouDescontoFranquia: bool
    IndicadorOutrosDanos: bool
    IndicadorPossuiVitimaLesionada: bool
    IndicadorPossuiVitimaOcorrencia: bool
    IndicadorUsoGuincho: bool
    TipoBeneficio: int
    TipoGuincho: int
    IndicadorVeiculoNaOficina: bool
    NomeCidadeOcorrencia: str


@dataclass
class AvisoTerceiro:
    CanalAbertura: Optional[str]
    CodigoEvento: int
    CodigoOrgaoEmissor: int
    CodigoRegional: Optional[str]
    CodigoTipoPessoaReclamante: int
    DataAberturaAviso: Optional[str]
    DataOcorrencia: Optional[str]
    DescricaoOcorrencia: Optional[str]
    DescricaoLocalOcorrencia: Optional[str]
    UfOcorrencia: Optional[str]
    NomeBairroOcorrencia: Optional[str]
    CepOcorrencia: int
    IndicadorBoletimOcorrencia: bool
    IndicadorOptouDescontoFranquia: bool
    IndicadorOutrosDanos: bool
    IndicadorPossuiVitimaLesionada: bool
    IndicadorPossuiVitimaOcorrencia: bool
    IndicadorUsoGuincho: bool
    TipoBeneficio: int
    TipoGuincho: int
    IndicadorVeiculoNaOficina: bool
    NomeCidadeOcorrencia: Optional[str]


@dataclass
class OficinaSegurado:
    Codigo: int
    Cep: int
    IndicadorFastService: bool
    VersaoOrcamento: int
    Valor: int
    ValorLiquidoEstimativaComplementar: int
    ValorLiquidoEstimativaFornecimentoPecas: int
    ClassificacaoPrioridade: int
    TipoFormaPagamento: Optional[str]
    Indicador24H: bool


@dataclass
class OficinaTerceiro:
    Codigo: int
    Cep: int
    IndicadorFastService: bool
    VersaoOrcamento: int
    Valor: int
    ValorLiquidoEstimativaComplementar: int
    ValorLiquidoEstimativaFornecimentoPecas: int
    ClassificacaoPrioridade: int
    TipoFormaPagamento: Optional[str]
    Indicador24H: bool


@dataclass
class Condutor:
    CodigoSequencial: int
    DataNascimento: str
    EstadoCivil: int
    IndicadorSegurado: bool
    NomePrincipalApolice: str
    NomeSinistro: str
    Sexo: str
    Tipo: int
    QuantidadeCpfCnpjCheckListCondutor: int
    IndicadorCondutorSinistroPossuiCotacao: bool
    IndicadorCondutorSinistroIgualCondutorPrincipal: bool
    IndicadorCondutorSinistroMenor25Anos: bool


@dataclass
class RegistroNacionalSinistro:
    DataOcorrencia: str
    TipoIndenizacao: int


@dataclass
class CoberturasApolice:
    Basica: dict
    RcfDanosMateriais: dict
    ValorTotalIS: int


@dataclass
class Apolice:
    Coberturas: CoberturasApolice
    CodigoRamoContrato: int
    DataFimVigencia: str
    IndicadorApoliceRenovadaAposOcorrencia: bool
    TipoUtilizacaoVeiculoParticular: bool
    DataPrimeiraEmissao: str


@dataclass
class Segurado:
    QuantidadeCpfCnpjCheckListSegurado: int
    IndicadorConstatacaoDanosOcrSegurado: bool
    IndicadorPessoaFisica: bool
    PossuiVistoriaPendente: bool
    QuantidadeTotalTerceirosEnvolvidos: int


@dataclass
class Veiculo:
    QuantidadeInvestigacaoChassiCheckList: int
    DescricaoCategoriaTarifaria: str
    IndicadorListaRestritivaTotal: bool
    IndicadorLeilao: bool
    IndicadorMoto: bool
    QuantidadeSinistrosRNS: int


@dataclass
class YelumRequest:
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
    Apolice: Apolice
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
        """
        Create a YelumRequest instance from a dictionary, properly converting nested objects.
        
        Args:
            data: Dictionary containing the request data
            
        Returns:
            YelumRequest instance with properly converted nested objects
        """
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
        data['Apolice'] = Apolice(**apolice_data)
        
        # Convert Segurado
        data['Segurado'] = Segurado(**data['Segurado'])
        
        # Convert Veiculo
        data['Veiculo'] = Veiculo(**data['Veiculo'])
        
        return cls(**data)

    @classmethod
    def from_json_file(cls, json_file_path: str) -> 'YelumRequest':
        """
        Create a YelumRequest instance from a JSON file.
        
        Args:
            json_file_path: Path to the JSON file
            
        Returns:
            YelumRequest instance
        """
        with open(json_file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return cls.from_dict(data)
