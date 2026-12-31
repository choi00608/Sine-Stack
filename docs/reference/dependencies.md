# 의존성과 라이선스 현황

[문서 목록](../README.md) · [개발 안내](../development.md)

## Sine Stack 자체 라이선스

Sine Stack의 자체 코드와 관련 문서는 [MIT License](../../LICENSE)로 제공합니다. 저작권자는 `2026 choi00608`입니다. MIT는 저작권 및 허가 고지를 유지하는 조건으로 사용·수정·재배포·상업적 이용을 허용하며, 소프트웨어는 보증 없이 제공됩니다. 정확한 조건은 LICENSE 원문을 기준으로 합니다.

외부 코드 및 별도 라이선스가 명시된 파일에는 각 원래 라이선스가 적용됩니다. 루트 LICENSE는 외부 코드의 저작권이나 라이선스를 변경하지 않습니다.

## 외부 의존성

| 구성 요소 | 버전 | 관리 방식과 고지 |
|---|---|---|
| JUCE | 8.0.12 | CMake FetchContent로 고정 태그 사용; AGPLv3 또는 JUCE 상용 라이선스 |
| Signalsmith Stretch | 1.3.2 | 양쪽 프로젝트의 Source/ThirdParty에 포함; MIT 고지 포함 |
| Signalsmith Linear | 0.6.6 | 양쪽 프로젝트의 Source/ThirdParty에 포함; MIT 고지 포함 |

Signalsmith Stretch에는 Live 피치 지연 모드를 위한 선택적 `windowAsymmetry` 전달 수정이 있습니다. 원본 커밋과 수정 내용은 각 프로젝트의 외부 코드 README에 기록되어 있습니다.

- [AU 외부 코드 출처](../../sine%20stack%20au/Source/ThirdParty/README.md)
- [VST3 외부 코드 출처](../../sine%20stack%20vst3/Source/ThirdParty/README.md)
- [AU 외부 코드 고지문](../../sine%20stack%20au/Source/ThirdPartyNotices.txt)
- [VST3 외부 코드 고지문](../../sine%20stack%20vst3/Source/ThirdPartyNotices.txt)
- [Signalsmith Stretch 라이선스](../../sine%20stack%20au/Source/ThirdParty/Signalsmith-Stretch-LICENSE.txt)
- [Signalsmith Linear 라이선스](../../sine%20stack%20au/Source/ThirdParty/signalsmith-linear/LICENSE.txt)

## 1.0.6 번들에 포함된 파일

세 형식 모두 `Contents/Resources/`에 아래 파일을 포함합니다. [전체 구성 요소와 고지 목록](../../THIRD_PARTY_NOTICES.md)은 macOS 빌드의 JUCE 8.0.12 컴파일 의존성을 기준으로 작성했습니다.

| 파일 | 내용 |
|---|---|
| LICENSE | Sine Stack 자체 MIT 라이선스 |
| THIRD_PARTY_NOTICES.md | 구성 요소와 라이선스 목록 |
| JUCE-LICENSE.md | JUCE 8.0.12의 LICENSE.md |
| ThirdPartyNotices.txt | Signalsmith Stretch와 Linear의 MIT 전문 |
| [THIRD-PARTY-LICENSES.txt](../../packaging/licenses/THIRD-PARTY-LICENSES.txt) | VST3·AU SDK, 텍스트, 이미지, 압축, 오디오 라이브러리와 하위 코드의 고지 |
| [AGPL-3.0.txt](../../packaging/licenses/AGPL-3.0.txt) | GNU AGPLv3 원문 |

JUCE 버전이나 활성 모듈이 바뀌면 두 프로젝트의 컴파일 의존성과 개별 소스 고지를 다시 대조하고 `scripts/versioning.py`의 JUCE 고지 해시를 확인합니다. 설치·패키징 시 파일이 없거나 원본과 다르면 검사가 중단됩니다.

## JUCE를 포함한 배포물

JUCE 모듈은 AGPLv3와 JUCE 상용 라이선스 중 적용 가능한 조건을 따라 사용합니다. Sine Stack 자체 코드에 MIT를 적용해도 JUCE를 포함한 완성 바이너리 전체가 MIT만으로 배포되는 것은 아닙니다. AGPLv3 방식으로 배포한다면 결합된 프로그램에 대한 AGPLv3의 소스 제공 등 의무를 충족해야 하며, 상용 라이선스 방식이라면 해당 JUCE 계약 조건을 충족해야 합니다.

- [JUCE 8.0.12 라이선스와 포함 의존성 목록](https://github.com/juce-framework/JUCE/blob/8.0.12/LICENSE.md)
- [JUCE 8 라이선스 계약](https://juce.com/legal/juce-8-licence/)
- [GNU AGPLv3 원문](https://www.gnu.org/licenses/agpl-3.0.html)

JUCE 내부에 포함된 SDK·라이브러리도 각 라이선스와 고지를 유지해야 합니다. 재배포 시 Sine Stack의 LICENSE와 사용한 외부 코드의 라이선스·고지를 함께 제공하세요. 이 문서는 기존 배포 파일의 라이선스 준수 검증이나 JUCE 상용 라이선스 보유 여부를 보증하지 않습니다.

## 1.0.6 macOS 검증 기록

- AU·VST3 양쪽의 컴파일 의존성에서 JUCE 14개 모듈의 소스와 헤더 1,905개를 확인했습니다. JUCE 라이선스 문서의 의존성 10개 항목과 Signalsmith 두 라이브러리를 대조했습니다. Ogg와 Vorbis는 JUCE 목록에서 한 항목입니다.
- AU·VST3·Standalone이 동적으로 연결하는 27개 라이브러리는 모두 macOS 시스템 제공 항목입니다. 별도로 설치하는 호스트와 빌드 도구는 이 목록에서 제외했습니다.
- PKG, tar.gz 및 사용자 폴더 설치본 모두에서 각 번들의 전체 파일, 고지 6개, Universal 아키텍처와 ad-hoc 서명을 확인했습니다. 고지를 한 개씩 변조한 임시 사본 6개는 모두 검사를 통과하지 못했습니다.
- 오디오 검사 2개, VST3 호스트, 버전 관리 테스트 9개 및 CMake 재구성, 설치 선택 조합 7개와 임시 환경 설치 테스트 11개가 통과했습니다. 설치 직후 auval에 이전 버전이 표시돼 AU 폴더의 수정 시각을 갱신한 뒤 1.0.6 등록과 검증 통과를 확인했습니다.
