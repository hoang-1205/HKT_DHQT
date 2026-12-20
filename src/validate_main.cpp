// nestra_validate input.json output.json  -> prints JSON verdict, exit code 0 if valid, 1 otherwise.
#include <chrono>
#include <cstdio>
#include "validator.hpp"

int main(int argc, char** argv) {
    if (argc < 3) { std::fprintf(stderr, "usage: nestra_validate input.json output.json\n"); return 2; }
    auto t0 = std::chrono::steady_clock::now();
    try {
        nestra::Instance in = nestra::loadInstance(argv[1]);
        std::string text = nestra::readFile(argv[2]);
        nestra::Validator v(in);
        nestra::ValidationResult r = v.validateText(text);
        r.seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        std::printf("%s\n", nestra::resultToJson(r).c_str());
        return r.valid ? 0 : 1;
    } catch (const std::exception& e) {
        std::printf("{\"valid\": false, \"n\": 0, \"errors\": [\"%s\"]}\n", e.what());
        return 1;
    }
}
