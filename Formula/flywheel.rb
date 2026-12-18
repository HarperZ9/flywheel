# Homebrew formula for the flywheel command (PyPI distribution flywheel-verify).
#
#   brew tap HarperZ9/flywheel https://github.com/HarperZ9/flywheel
#   brew install flywheel
#
# The url and sha256 name the PyPI sdist of one release. They are rewritten by
# scripts/package_manager_bump.py after that release is on PyPI, and
# tests/test_package_manager_manifests.py checks them against pyproject.toml.
class Flywheel < Formula
  include Language::Python::Virtualenv

  desc "Run any model, keep a receipt you can recheck offline"
  homepage "https://github.com/HarperZ9/flywheel"
  url "https://files.pythonhosted.org/packages/67/4f/9e6e059144110ac0664c531b58c97b034dc0922a0f10dbc0395589d8c6d9/flywheel_verify-2.3.0.tar.gz"
  sha256 "116b45b844a65a6f4b9d16527f15d975c95310b5c0917087578346988b8d3eba"
  license "MIT"

  depends_on "python@3.13"

  # No resource blocks: flywheel-verify has zero runtime dependencies.

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_match "flywheel #{version}", shell_output("#{bin}/flywheel --version")
  end
end
