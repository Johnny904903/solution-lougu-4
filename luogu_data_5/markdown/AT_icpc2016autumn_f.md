# AT_icpc2016autumn_f Escape from the Hell

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 堆, 枚举, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_icpc2016autumn_f

## 题目描述

一天，佛陀在地狱里发现了一个上班族。他作恶多端，甚至强迫下属加班。然而，他在一生中还是做了一件善事：为了救下属的性命，他拒绝了客户的一个不合理要求。佛陀认为，作为这件善事的奖励，这个上班族应该有一次从地狱逃脱的机会。佛陀取来一根蜘蛛丝，把它垂入地狱。

这个上班族顺着蜘蛛丝向上爬，但路程长达 $L$ 米，一天之内无法逃出。他有 $N$ 瓶能量饮料，每天喝一瓶。喝下第 $i$ 瓶能量饮料的那一天，他白天可以爬 $A_i$ 米，之后在夜里滑下 $B_i$ 米。如果他白天能到达高度大于或等于 $L$ 米的位置，他就能逃脱，而不会滑下。$N$ 天之后，蛛丝就会被切断。

他意识到其他罪人在夜里也爬这根蛛丝。他们在第 $i$ 个夜晚爬 $C_i$ 米，白天不会滑下。如果他们追上了这个上班族，他们就会发生冲突，蛛丝就会被切断。因此，他必须在其他罪人追上他之前逃脱。你的任务是编写一个程序，计算能量饮料的最佳饮用顺序，并输出他能够逃脱的最早天数。如果他无法逃脱，程序应输出 $-1$。

## 输入格式

>$N$ $L$  
>$A_1$ $B_1$  
>$\dots$  
>$A_N$ $B_N$  
>$C_1$  
>$\dots$  
>$C_N$

第一行两个整数 $N(1\le N\le 10^5)$ 和 $L(1\le L\le 10^5)$，依次为能量饮料的数量和蜘蛛丝的长度。

接下来 $N$ 行每行代表一瓶能量饮料：喝了这瓶饮料后，他白天可以爬 $A_i(1\le A_i \le 10^9)$ 米，晚上会滑下 $B_i(1\le B_i\le 10^9)$ 米。

然后 $N$ 行每行一个整数，第 $i$ 个整数 $C_i(1\le C_i\le 10^9)$ 代表罪人们在第 $i$ 天往上爬 $C_i$ 米。

## 输出格式

输出他能够逃脱的最早天数。如果他无法逃脱，输出 $-1$。

## 提示

题目背景来源于芥川龙之介著短篇小说《蜘蛛丝》。——译者注

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：蜘蛛丝笑传之 Climb Catch Buddha

- 作者：clx201022（UID 552688）
- 发布时间：2026-10-10 16:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s24sa4oy

## 排序

先不考虑能不能爬到 $L$ 米，只考虑怎样不被追上。

设 $D_i = A_i - B_i$，即这瓶饮料对高度在这一天内的总贡献。

显然按 $D_i$ 降序饮用对不被追上这一点是不劣的。

因为饮料没有预设顺序，以下默认 $D_i$ 降序排序作为顺序。

## 贪心

设前 $k$ 天上班族一直再爬，第 $k+1$ 天出去。

按第 $k+1$ 天喝的饮料是在前 $k$ 瓶饮料内还是在后 $n-k$ 瓶饮料内分两种情况：

### 在后 $n-k$ 瓶饮料内

前 $k$ 天喝前 $k$ 瓶饮料最优，不被罪人追上当且仅当对于任意 $i\in[1,k]$ 都有

$$
\sum_{j=1}^{i} C_i<\sum_{j=1}^i D_i
$$

在不被罪人追上的前提下，第 $k+1$ 天能逃出去当且仅当

$$
\sum_{j=1}^k D_j + \max_{i=k+1}^{n} A_i\ge L
$$

预处理后缀最大 $A$ 是容易检查的。

### 在前 $k$ 瓶饮料内

前 $k$ 天喝除了选择在 $k+1$ 天喝的饮料的其余前 $k+1$ 瓶饮料中的 $k$ 瓶。

令第 $k+1$ 天喝的饮料为 $j$。

则能不被罪人追上需要对于任意 $i\in[1,j-1]$，

$$
\sum_{p=1}^i C_p<\sum_{p=1}^i D_p
$$

且对于任意 $i\in[j,k]$，

$$
\sum_{p=1}^iC_p<(\sum_{p=1}^{i+1}D_p)-D_j
$$

前一个条件是容易统计的，但后一种呢？

设

$$
Q_i=\sum_{p=1}^{i+1}D_p-\sum_{p=1}^iC_p
$$

则后一个条件等价于对于任意 $i\in[j,k]$，

$$
D_j<Q_i
$$

固定 $j$，设 $fail_j$ 为最小的不满足条件的 $k$，此时

$$
D_j\ge Q_{fail_j}
$$

对于每个 $j$，可选择的 $k$ 必然满足 $j\le k<fail_j$。

这种情况最后能到达的最高高度可以理解为前 $k+1$ 瓶饮料的总贡献加起来，并且第 $j$ 瓶饮料不用滑下。

即上班族能在第 $k+1$ 天逃出需要

$$
(\sum_{i=1}^{k+1}D_i)+B_j\ge L
$$

求 $fail$ 的方式可以自由发挥。

## 实现

记得加换行。

:::success[[AC Submission](https://atcoder.jp/contests/jag2016autumn/submissions/80052332)]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

struct Bottle
{
    ll A, B, D;
    void input()
    {
        cin >> A >> B;
        D = A - B;
    }
};

int main()
{
    int N;
    ll L;
    cin >> N >> L;
    
    vector<Bottle> bot(N);
    for (auto &i : bot) i.input();
    
    vector<ll> C(N + 1, 0);
    for (int i = 1; i <= N; i++) cin >> C[i];
    
    sort(bot.begin(), bot.end(), [](const Bottle& x, const Bottle& y) {return x.D > y.D;}); // 按 D 降序排序
    
    vector<ll> A(N + 1), B(N + 1), D(N + 1);
    for (int i = 1; i <= N; i++) A[i] = bot[i - 1].A, B[i] = bot[i - 1].B, D[i] = bot[i - 1].D;
    
    vector<ll> smD(N + 1, 0); // D 的前缀和
    for (int i = 1; i <= N; i++) smD[i] = smD[i - 1] + D[i];
    
    vector<ll> smC(N + 1, 0); // C 的前缀和
    for (int i = 1; i <= N; i++) smC[i] = smC[i - 1] + C[i];
    
    vector<ll> sufMaxA(N + 1, A[N]); // 后缀最大 A
    for (int i = N - 1; i >= 1; i--) sufMaxA[i] = max(sufMaxA[i + 1], A[i]);
    
    vector<ll> Q(N, 0);
    for (int i = 1; i < N; i++) Q[i] = smD[i + 1] - smC[i];
    
    vector<int> fail(N, N); // 求 fail
    
    vector<int> idxQ(N - 1); // 1 ~ N - 1
    iota(idxQ.begin(), idxQ.end(), 1);
    sort(idxQ.begin(), idxQ.end(), [&](const int &x, const int &y) {return Q[x] < Q[y];});
    
    set<int> st;
    
    int p = 0;
    for (int i = N - 1; i >= 1; i--)
    {
        while (p < N - 1 && Q[idxQ[p]] <= D[i]) st.insert(idxQ[p++]); // D[i] 单调递增，现在 <= D[<i] 肯定也 <=
        auto it = st.lower_bound(i);
        if (it != st.end()) fail[i] = *it;
    } // 实时维护 <= D[i] 的 Q，查询最小是容易的
    
    priority_queue<pair<ll, int> > pq;
    
    for (int k = 0; k < N; k++)
    {
        if (k)
        {
            if (smD[k] <= smC[k]) break;
            pq.emplace(B[k], fail[k]);
            while (pq.size() && pq.top().second <= k) pq.pop();
            if (pq.size() && smD[k + 1] + pq.top().first >= L)
            {
                cout << k + 1 << '\n';
                return 0;
            }
        }
        if (smD[k] + sufMaxA[k + 1] >= L)
        {
            cout << k + 1 << '\n';
            return 0;
        }
    }
    
    cout << -1 << '\n';
    return 0;
}
```
:::

## 创作声明

本文遵循 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 协议。

保证本文不含 AIGC 内容。

转载示例如下：

> ```py
> [原文](https://www.luogu.com.cn/article/s24sa4oy)作者为 [clx201022](https://www.luogu.com.cn/user/552688)，转载人保证会遵循 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 协议：以适当的方式署名，不以盈利为目的进行转载，并以相同方式共享。
> ```

---

