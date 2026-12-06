using HarmonyLib;
using MegaCrit.Sts2.Core.Helpers;
using MegaCrit.Sts2.Core.Logging;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Models.CardPools;
using CalyrexMod.CardPools;

namespace CalyrexMod.Patching;

[HarmonyPatch]
public static class CalyrexVisualPatches
{
    private const string EnergyIconTres = "res://CalyrexMod/icons/energy_calyrex.tres";

    // 卡牌能量图标：蕾冠王卡池用皇冠图标
    [HarmonyPatch(typeof(CardPoolModel), nameof(CardPoolModel.EnergyIconPath), MethodType.Getter)]
    [HarmonyPostfix]
    private static void EnergyIconPathPostfix(CardPoolModel __instance, ref string __result)
    {
        try
        {
            if (__instance is CalyrexCardPool)
            {
                __result = EnergyIconTres;
            }
        }
        catch (System.Exception ex)
        {
            Log.Info($"[CalyrexMod] CalyrexVisualPatches: {ex}");
        }
    }

    // 0.111 起 res://images/atlases/*.sprites/*.tres 由 AtlasManager 接管，
    // pck 里直接放入的同名 .tres 不再生效；这里把 calyrex 能量图标直接指到 mod 资源。
    [HarmonyPatch(typeof(EnergyIconHelper), nameof(EnergyIconHelper.GetPath), new[] { typeof(string) })]
    [HarmonyPostfix]
    private static void EnergyIconHelperPathPostfix(string prefix, ref string __result)
    {
        try
        {
            if (string.Equals(prefix, "calyrex", System.StringComparison.OrdinalIgnoreCase))
            {
                __result = EnergyIconTres;
            }
        }
        catch (System.Exception ex)
        {
            Log.Info($"[CalyrexMod] EnergyIconHelper patch: {ex}");
        }
    }
}
