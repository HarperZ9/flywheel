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
  url "https://files.pythonhosted.org/packages/19/53/202e798293395798a7a19e3d6722e67130a2345686d42f175611dc65d93b/flywheel_verify-2.1.0.tar.gz"
  sha256 "60924c5c21f7080afe54ef2f85a715f382271c040b75f6b0af57a26e4df7444d"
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
