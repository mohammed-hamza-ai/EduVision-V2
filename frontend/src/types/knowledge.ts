export interface UploadDocumentResponse {
  document_id: string;
  filename: string;
  knowledge_records: number;
  indexed_records: number;
  status: string;
}

export interface DocumentSummary {
  document_id: string;
  filename: string;
  status: string;
  page_count: number;
  knowledge_record_count: number;
  created_at: string;
}

export interface DocumentImage {
  page_number: number;
  image_index: number;
  file_path: string;
}

export interface DocumentDetail {
  document_id: string;
  filename: string;
  file_type: string;
  status: string;
  created_at: string;
  metadata: Record<
    string,
    unknown
  >;
  knowledge_record_count: number;
  images: DocumentImage[];
}

export interface DocumentAssociationRequest {
  document_ids: string[];
}

export interface DocumentAssociationResponse {
  conversation_id: string;
  document_ids: string[];
}

export interface ImageRequest {
  conversation_id: string;
  message_id: string;
}

export interface RetrievedImage {
  document_id: string;
  filename: string;
  page_number: number;
  image_index: number;
  image_url: string;
}

export interface WebImage {
  title: string;
  image_url: string;
  source_url: string;
}

export interface WebImageResponse {
  images: WebImage[];
}

export interface Animation {
  title: string;
  video_id: string;
  video_url: string;
  thumbnail_url: string;
  channel_name: string;
}

export interface AnimationResponse {
  animations: Animation[];
}