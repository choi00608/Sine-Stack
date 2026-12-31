# Both projects seal the same licence set into the plug-in and standalone targets.
function(sinestack_seal_bundle target)
    set(notices
        "${SINESTACK_ROOT}/LICENSE"
        "${SINESTACK_ROOT}/THIRD_PARTY_NOTICES.md"
        "${SINESTACK_ROOT}/packaging/licenses/AGPL-3.0.txt"
        "${SINESTACK_ROOT}/packaging/licenses/THIRD-PARTY-LICENSES.txt"
        "${CMAKE_CURRENT_SOURCE_DIR}/Source/ThirdPartyNotices.txt")
    set(resources "$<TARGET_BUNDLE_DIR:${target}>/Contents/Resources")
    set_property(TARGET ${target} APPEND PROPERTY LINK_DEPENDS ${notices} "${JUCE_SOURCE_DIR}/LICENSE.md")
    add_custom_command(TARGET ${target} POST_BUILD
        COMMAND "${CMAKE_COMMAND}" -E make_directory "${resources}"
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different ${notices} "${resources}"
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different "${JUCE_SOURCE_DIR}/LICENSE.md" "${resources}/JUCE-LICENSE.md"
        COMMAND /usr/bin/codesign --force --sign - --timestamp=none "$<TARGET_BUNDLE_DIR:${target}>"
        COMMAND /usr/bin/codesign --verify --deep --strict "$<TARGET_BUNDLE_DIR:${target}>"
        VERBATIM)
endfunction()
