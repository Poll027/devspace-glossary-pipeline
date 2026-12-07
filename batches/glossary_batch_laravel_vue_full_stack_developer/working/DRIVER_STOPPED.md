# STOPPED glossary_batch_laravel_vue_full_stack_developer

command failed (1): /home/azureuser/env/bin/python /home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/glm_generate.py '/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/batches/glossary_batch_laravel_vue_full_stack_developer' 'c1'
^^^^
  File "/usr/lib/python3.12/urllib/request.py", line 559, in error
    return self._call_chain(*args)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/urllib/request.py", line 492, in _call_chain
    result = func(*args)
             ^^^^^^^^^^^
  File "/usr/lib/python3.12/urllib/request.py", line 639, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 429: Too Many Requests

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/glm_generate.py", line 191, in <module>
    main()
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/glm_generate.py", line 160, in main
    text = call_glm(client, model, prompt if not errs else prompt + "\n\nYour previous answer failed these checks, fix them and resend the full JSON:\n- " + "\n- ".join(errs))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/glm_generate.py", line 85, in call_glm
    r = converse_ladder(client, model, **kw)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/bedrock_llm.py", line 149, in converse_ladder
    r = client.converse(modelId=m, **kw)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/llm_azure.py", line 206, in converse
    return from_chat(_post(body, "/chat/completions")) if chat else from_responses(_post(body))
                                                                                   ^^^^^^^^^^^
  File "/home/azureuser/roles/laravel_vue_full_stack_developer/glossary/00_GLOSSARY_PIPELINE_CORE/scripts/llm_azure.py", line 193, in _post
    raise _error(e.code, e.read().decode(errors="replace"), e.headers.get("retry-after"))
llm_azure.ThrottlingError: HTTP 429: {
  "error": {
    "message": "The model was unable to complete inference due to an internal error.",
    "type": "invalid_request_error",
    "param": null,
    "code": "rate_limit_exceeded"
  }
} (retry-after 30s)


Spend so far $6.93. Fix the cause, then rerun the same command (finished stages are skipped).
