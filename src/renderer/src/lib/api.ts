import type { IlustreManutencaoAPI } from '../../../preload/index'

declare global {
  interface Window {
    ilustreManutencao: IlustreManutencaoAPI
  }
}

export const api = window.ilustre-manutencao
