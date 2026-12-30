# AT1202Contest_j Hated Number

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT1202Contest_j

## 题目描述

给定正整数 $ X,\ M\ (X\ \leq\ M) $。
你喜欢 $ M $ 及以下的正整数，但是唯独讨厌 $ X $。因此，你决定创建一个满足以下条件的集合 $ S $：
- $ S $ 由不超过 $ 10^5 $ 的不同的正整数组成。
- $ S $ 的元素个数不超过 $ 20 $。
- 对于满足 $ 1\ \leq\ k\ \leq\ M,\ k\ \neq\ X $ 的任意正整数 $ k $，存在 $ S $ 的一个子集，其元素之和为 $ k $。
- 不存在 $ S $ 的一个子集，其元素之和为 $ X $。

判断是否存在这样的集合 $ S $，如果存在，输出其中一个满足条件集合。
对于每个输入，回答 $ T $ 个测试用例。

## 输入格式

输入以以下格式给出：
> $ T $ $ \mathrm{case}_1 $ $ \vdots $ $ \mathrm{case}_T $

每个测试用例以以下格式给出：
> $ X\ M $

## 输出格式

对于每个输入，如果满足条件的集合 $ S $ 不存在，输出 $ -1 $；如果存在，输出一个满足条件的集合 $ S $，并以以下格式输出：
> $ N $ $ a_1\ a_2\ \dots\ a_N $

其中， $ N $ 是集合 $ S $ 的元素个数， $ (a_1,\ a_2,\ \dots,\ a_N) $ 是按升序排列的集合 $ S $ 的元素，满足以下约束：
- $ 1\ \leq\ N\ \leq\ 20 $
- $ 1\ \leq\ a_1\ \lt\ a_2\ \lt\ \dots\ \lt\ a_N\ \leq\ 10^5 $

对于每个输入，输出之后换行。
### 约束条件
- $ 1\ \leq\ T\ \leq\ 100 $
- $ 1\ \leq\ X\ \le\ M\ \leq\ 10^5 $
- $ M\ \geq\ 2 $
- 输入均为整数

Translate by [@XYQ_102](https://www.luogu.com.cn/user/712337)

## 样例

### 样例输入 #1

```text
3
4 6
3 7
11 11
```

### 样例输出 #1

```text
3
1 2 5
-1
4
1 2 3 4
```

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT1202Contest_j Hated Number

- 作者：stripe_python（UID 928879）
- 发布时间：2026-05-02 14:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pkbka1ys

模拟赛 T1。绿题做一整场荣获 45pts，爆爆爆。

> 给出 $x,m$。你需要构造一个整数集合 $S$，满足：
> - $|S| \le 20$；
> - $\forall i\in S, 1 \le i \le 10^5$；
> - $\forall 1 \le k \le m \land k \ne x, \exists T \subseteq S, \sum \limits_{i \in T} i=k$；
> - $\forall T \subseteq S, \sum \limits_{i \in T} i\ne x$。
>
> 输出构造或报告无解。
>
> 多测，$T \le 100$，$1 \le x \le m \le 10^5$，2 秒，1024 MB。

考虑没有 $x$ 的限制时咋做。最简单的想法就是拆二进制，构造 $S=\{1,2,4,\cdots\}$。

考虑 $x=m$ 咋做，可以在拆二进制的基础上改一下。我们找出 $2^{i+1}-1 < x$ 的最小的 $i$，构造 $S=\{1,2,4,\cdots,2^i,x-2^i\}$。前半段覆盖了 $[1, 2^{i+1}-1]$，加上 $x-2^i$ 就覆盖了 $[1,x-1]$。

记 $k=x-2^i$，如果 $k$ 是 $2$ 的幂就爆了，修一下：

- 若 $k=1$，考虑构造 $\{1,2,4,\cdots,2^i-2,k+2\}$。
  - 赛时漏了这个 case，于是被创飞了。
- 若 $k\ge 2$，考虑构造 $\{1,2,4,\cdots,2^i-1,k+1\}$。

现在我们可以覆盖 $[1,x-1]$ 且不覆盖 $x$。下一步就是造出 $[x+1,m]$。

从 $x+1$ 开始倍增，依次加入 $(x+1) \times 2^i$。但是这个依然会爆，原因是 $2x+1,3x+2,\cdots$ 这种数造不出来。但是扔一个 $2x+1$ 进去就解决了。

检查一下 $S$，如果值域不符合要求，或者出现了相同数据就断言无解。$|S|$ 不会超过 $2 \log n+2$，可以通过。

```cpp line-numbers
int m, x;
vector<int> vec;
void work() {
    int i = 0;
    for (; (1 << (i + 1)) - 1 < x; i++) 
        vec.emplace_back(1 << i); 
    int k = x - (1 << i);
    if (k == 0) return;
    if (popcount(k) != 1) return vec.emplace_back(k), void();
    if (k == 1 && i >= 4) vec.back() -= 2, vec.emplace_back(3);
    else vec.back() -= 1, vec.emplace_back(k + 1);
}

void _main() {
    cin >> x >> m;
    vec.clear(), work();
    if (2 * x + 1 <= m) vec.emplace_back(2 * x + 1);
    for (int i = x + 1; i <= m; i *= 2) 
        vec.emplace_back(i);
    sort(vec.begin(), vec.end());
    if (vec[0] == 0) return cout << -1 << '\n', void();
    for (int i = 1; i < (int)vec.size(); i++) 
        if (vec[i] == vec[i - 1]) return cout << -1 << '\n', void();
    cout << vec.size() << '\n';
    for (int i : vec) cout << i << ' ';
    cout << '\n';
}
```

---

### 题解 2：题解：AT1202Contest_j Hated Number

- 作者：#SUSPENDED#（UID 1409223）
- 发布时间：2026-08-20 11:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t32w8qw9

# AT1202Contest_j Hated Number 题解

看到这道题，第一反应是：如果没有 $X$ 的限制，这题是不是 trivial？

显然是的。放 $1, 2, 4, 8, \dots$ 就行了，能凑出任意正整数，经典二进制拆分。

但现在有个 $X$ 不能凑出来，那怎么办？**把它隔开就行了**。

---

## 思路

把 $[1, M]$ 切成两半：

- 左边 $[1, X-1]$：用一堆小数凑
- 右边 $[X+1, M]$：用一堆大数凑

中间 $X$ 空着，左边够不到，右边超不过，$X$ 自然就被跳过了。

---


### 怎么凑左边 $[1, X-1]$

直接照搬二进制拆分。

先放 $1, 2, 4, 8, \dots$，能覆盖到 $[1, 2^i-1]$。放到不能再放为止（再放总和就 $\ge X$ 了）。

假设此时总和是 $2^i - 1$，还差 $k = X - 2^i$ 才能到 $X-1$。

- 如果 $k = 0$：完美，不用加了。
- 如果 $k > 0$ 且 $k$ 不是 $2$ 的幂：直接把 $k$ 丢进去。因为 $k \le 2^i - 1$，和前面区间有重叠，合并后就是连续的 $[1, X-1]$。
- 如果 $k$ 是 $2$ 的幂：$k$ 已经在集合里了，重复了。

这时候要微调一下。比如 $k=1$ 且规模够大，可以把最后一个数减 $2$，再加个 $3$；否则把最后一个数减 $1$，加个 $k+1$。这样仍然能覆盖 $[1, X-1]$，而且不会有重复。

规模太小的时候微调会出 $0$ 或负数，最后统一判掉就行。

---


### 怎么凑右边 $[X+1, M]$

左边所有数的和最多是 $X-1$，所以左边单独玩永远碰不到 $X$。现在需要一些 $\ge X+1$ 的数。

策略：先塞一个 $2X+1$ 当补丁，然后放 $X+1, 2(X+1), 4(X+1), \dots$ 做倍增。

---

## 一些坑点

构造完一定要排序检查：
- 有没有 $0$ 或负数（微调时规模太小会炸）
- 有没有重复元素
- 个数有没有超过 $20$

正常情况个数是 $O(\log M)$，远小于 $20$，可行。

---

~~求过 QwQ~~

---

### 题解 3：题解：AT1202Contest_j Hated Number

- 作者：slips（UID 1438920）
- 发布时间：2026-04-19 22:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xmmualqn

这个问题的目标是找出一组数字，让这些数字加起来能够凑出从 1 到 $M$ 之间的所有整数，但唯独不能凑出数字 $X$。

因此我们需要一组能够凑出连续数字的基础数字。这些数字必须满足一个规律，就是把它们从小到大排列后，每一个新加入的数字都不能比前面所有数字的总和还要大超过 $1$。如果我们想要跳过数字 $X$，那么所有比 $X$ 小的数字加起来的和必须刚好等于 $X-1$。如果这些数字的和大于或等于 $X$，我们就一定会凑出 $X$，这样就不符合要求了。

我们可以把找数字的过程分成两步。第一步是找出一组比 $X$ 小的数字，让它们能凑出从 $1$ 到 $X-1$ 的所有数。对于某些特定的数字，比如 $3$、$5$、$6$、$9$ 和 $10$，如果我们要求选出的数字各不相同，是没法刚好凑出 $X-1$ 却又不凑出 $X$ 的，所以这些情况直接确定做不到。对于其他的 $X$，我们可以通过尝试各种组合来找到符合条件的数字。

第二步是找出剩下的数字，让凑数的范围扩大到 $M$。为了避开 $X$，我们加入的第一个比 $X$ 大的数字应该是 $X+1$。有了 $X+1$ 和之前那些比 $X$ 小的数字，我们可以凑出从 $1$ 到 $X-1$，也可以凑出从 $X+1$ 到 $2X$ 的所有数。但这时候我们还是没法凑出那些余数刚好是 $X$ 的数字。

为了填补这个空缺，我们可以加入 $2X+1$。这能把原本需要用 $X$ 才能凑出来的数字转换成不需要 $X$ 的组合。接着我们用翻倍增加数字的方法，往集合里加入 $X+1$ 的 $2$ 倍、$4$ 倍、$8$ 倍等数字。通过这种方式，任何一个数字都可以拆分成商和余数。如果余数不是 $X$，就用第一步找好的数字凑余数。如果余数是 $X$，就利用 $2X+1$ 来转换。最后把找出来的数字去重并排好序，去掉那些超过 $M$ 或者 10 万的数字，就是最终的答案。

## AC代码
```cpp
#include<bits/stdc++.h>
using namespace std;
vector<int> sl;
bool flag;
void d(int t,int l,int c,vector<int> s){
    if(flag)return;
    if(c==t){sl=s;flag=1;return;}
    int lo=l+1,hi=min(t-c,c+1);
    for(int v=hi;v>=lo;v--){
        s.push_back(v);
        d(t,v,c+v,s);
        s.pop_back();
        if(flag)return;
    }
}
void solve(){
    int x,m;
    cin>>x>>m;
    sl.clear();flag=0;
    if(x-1>0){
        vector<int> tmp;
        d(x-1,0,0,tmp);
    }else flag=1;
    if(!flag||x==3||x==5||x==6||x==9||x==10){
        cout<<-1<<endl;return;
    }
    set<int> res(sl.begin(),sl.end());
    if(m>x){
        res.insert(x+1);
        res.insert(2*x+1);
        for(int i=1;i<=20;i++){
            long long v=1LL*(x+1)*(1<<i);
            if(v>100000)break;
            res.insert((int)v);
        }
    }
    vector<int> ans;
    for(int v:res)if(v<=m)ans.push_back(v);
    sort(ans.begin(),ans.end());
    while(!ans.empty()&&ans.back()>100000)ans.pop_back();
    cout<<ans.size()<<endl;
    for(auto i=0;i<ans.size();i++)
        cout<<ans[i]<<" ";
    cout<<endl;
}
int main(){
    int t;cin>>t;
    while(t--)solve();
    return 0;
}

---

### 题解 4：题解：AT1202Contest_j Hated Number

- 作者：_System_TSK_（UID 1990411）
- 发布时间：2026-01-10 17:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/et7rzhwr

# [AT1202Contest_j]Hated Number 
---
[problem](https://www.luogu.com.cn/problem/AT1202Contest_j)
---
#### 正文

贪心构造：从 $1$ 开始，当前能连续凑到 $R$，如果 $R+1$ 不等于 $X$，就加入 $R+1$，否则加入 $R+2$。

如果在过程中发现 $X$ 已经被之前的数凑出（即 $X\le R$），则无解（$-1$）。

如果构造完能覆盖 $1—M$（除了 $X$），输出。

注意边界：若 $X=1$ 则无解（因为凑 $1$ 必须用 $1$，但用了 $1$ 就能凑出 $X$）。

对某些对称情况（例如 $M$ 奇数且 $X=(M+1) \div 2=2$）也无解。

---

