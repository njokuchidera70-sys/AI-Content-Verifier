import json

from c2pa import C2paError, Reader

from .models import Scan

# Marks in the credentials that say "an AI made this"
AI_SOURCE_TYPES = (
    "trainedAlgorithmicMedia",
    "compositeWithTrainedAlgorithmicMedia",
    "algorithmicMedia",
)


def read_credentials(path):
    """Check an image file for C2PA credentials and return a result dict."""
    result = {
        "verdict": Scan.Verdict.NO_CREDENTIALS,
        "signer": "",
        "generator_tool": "",
        "details": {},
    }

    try:
        reader = Reader(str(path))
    except C2paError as e:
        # No credentials in the file (or the library couldn't read it)
        result["details"] = {"note": str(e)}
        return result
    except Exception as e:
        result["details"] = {"error": str(e)}
        return result

    try:
        data = json.loads(reader.json())
        manifests = data.get("manifests", {})
        manifest = manifests.get(data.get("active_manifest"), {})

        # Who signed it
        signature = manifest.get("signature_info", {})
        result["signer"] = signature.get("issuer") or signature.get("common_name") or ""

        # Which tool made it
        info = manifest.get("claim_generator_info") or []
        if info and isinstance(info, list):
            result["generator_tool"] = info[0].get("name", "")
        if not result["generator_tool"]:
            result["generator_tool"] = manifest.get("claim_generator", "")

        # Did the credentials pass the checks?
        state = data.get("validation_state", "")
        failures = (
            data.get("validation_results", {})
            .get("activeManifest", {})
            .get("failure", [])
        )
        real_failures = [f for f in failures if "untrusted" not in f.get("code", "")]
        invalid = state == "Invalid" or len(real_failures) > 0

        # Do the credentials say an AI made it?
        is_ai = False
        for assertion in manifest.get("assertions", []):
            if assertion.get("label", "").startswith("c2pa.actions"):
                for action in assertion.get("data", {}).get("actions", []):
                    if any(t in action.get("digitalSourceType", "") for t in AI_SOURCE_TYPES):
                        is_ai = True

        if invalid:
            result["verdict"] = Scan.Verdict.INVALID
        elif is_ai:
            result["verdict"] = Scan.Verdict.AI_GENERATED
        else:
            result["verdict"] = Scan.Verdict.VALID

        result["details"] = {
            "validation_state": state,
            "failures": [f.get("code", "") for f in failures],
            "claim_generator": manifest.get("claim_generator", ""),
        }
    except Exception as e:
        result["details"] = {"error": str(e)}
    finally:
        reader.close()

    return result