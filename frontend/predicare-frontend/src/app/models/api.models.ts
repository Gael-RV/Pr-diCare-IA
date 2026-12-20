/** Variables attendues par le modèle (mêmes noms que le schéma Pydantic PredictionInput). */
export interface DonneesMedicales {
  gender: string | null;              // "Female" | "Male"
  age: number | null;
  hypertension: number | null;        // 0 | 1
  heart_disease: number | null;       // 0 | 1
  smoking_history: string | null;     // never | former | current | ever | not current | No Info
  bmi: number | null;
  HbA1c_level: number | null;
  blood_glucose_level: number | null;
}

/** POST /documents/extraire */
export interface ExtractionReponse {
  message: string;
  document_id: number;
  donnees_extraites: DonneesMedicales;
  champs_manquants: string[];
}

/** POST /donnees */
export interface EnregistrementReponse {
  message: string;
  donnees_id: number;
  document_id: number | null;
}

/** PUT /donnees/{id} : crée une NOUVELLE ligne, avec un nouvel identifiant. */
export interface ModificationReponse {
  message: string;
  ancien_donnees_id: number;
  nouveau_donnees_id: number;
  validee: boolean;
}

/** POST /donnees/{id}/valider */
export interface ValidationReponse {
  message: string;
  donnees_id: number;
  validee: boolean;
}

/** Une analyse enregistrée. Les probabilités sont comprises entre 0 et 1. */
export interface Analyse {
  id: number;
  classe_predite: number;             // 0 = absence de diabète, 1 = diabète (selon le modèle)
  probabilite_classe_0: number;
  probabilite_classe_1: number;
  date_analyse: string;               // date ISO
}

/** POST /analyses/{id} */
export interface AnalyseReponse {
  message: string;
  analyse: Analyse & { donnees_id: number };
}

/** GET /analyses/historique/{id} (la plus récente en premier) */
export interface HistoriqueReponse {
  donnees_id: number;
  nombre_analyses: number;
  historique: Analyse[];
}

/** GET /donnees/{id} */
export interface DonneesConsultees extends DonneesMedicales {
  id: number;
  document_id: number | null;
  validee: boolean;
  date_creation: string;
}
