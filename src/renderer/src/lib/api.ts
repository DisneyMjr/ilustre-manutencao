import type { Ilustre ManutençãoAPI } from '../../../preload/index'

declare global {
  interface Window {
    ilustre-manutencao: Ilustre ManutençãoAPI
  }
}

export const api = window.ilustre-manutencao
