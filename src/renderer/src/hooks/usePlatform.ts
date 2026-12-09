import { createContext, useContext, useEffect, useState } from 'react'
import type { PlatformInfo } from '../../../shared/types'
import { getPlatformInfo } from '../../../shared/platform-info'

const defaultInfo = getPlatformInfo(globalThis.window?.ilustre-manutencao?.platform ?? 'win32')

const PlatformContext = createContext<PlatformInfo>(defaultInfo)

export function usePlatform(): PlatformInfo {
  return useContext(PlatformContext)
}

export function usePlatformLoader(): PlatformInfo {
  const [info, setInfo] = useState<PlatformInfo>(defaultInfo)
  useEffect(() => {
    window.ilustre-manutencao
      ?.platformInfo?.()
      .then(setInfo)
      .catch(() => {})
  }, [])
  return info
}

export { PlatformContext }
