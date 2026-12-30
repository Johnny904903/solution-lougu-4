# AT_pakencamp_2019_day3_f クリスマス飾り2

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2019_day3_f

## 题目描述

在 AtCoder 王国中，最高的塔被称为「AtCoder Tower」。为迎接圣诞节，塔上直线排列着 $N$ 个装饰品。

这些装饰品共有 $N$ 种颜色，编号分别为色 $1$、色 $2$、色 $3$，一直到色 $N$。最初，从左到右第 $i$ 个装饰品的颜色是 $A_i$。

国王高桥君打算选择性地去掉一些装饰品，使剩下的装饰品排列显得「美观」。所谓「美观」需要满足以下两个条件：

- 剩下的装饰品颜色种类不超过 $2$ 种。
- 不存在两个相邻装饰品的颜色相同的情况。

例如，如果处理后剩下的装饰品排列如\[A\] \[B\]所示，就算达到了「美观」。然而，如果排列如\[C\] \[D\]所示，则不算「美观」。

在未来的 $Q+1$ 天内，塔上的装饰品会有 $Q$ 次颜色变化：在第 $i$ 天的晚上，第 $X_i$ 个装饰品的颜色会被改为色 $Y_i$。

请在每个第 $i$ 天中午，回答如下问题：

- 最少需要移除多少个装饰品，才能让排列达到「美观」状态？

## 输入格式

输入按照以下格式给出：

> $N$ $A_1$ $A_2$ $A_3$ ... $A_N$ $Q$ $X_1$ $Y_1$ $X_2$ $Y_2$ $X_3$ $Y_3$ ... $X_Q$ $Y_Q$

## 输出格式

输出 $Q+1$ 行。  
每行输出一个整数，第 $i$ 行表示在第 $i$ 天中午，达到「美观」状态须移除的最少装饰品数量。

## 样例

### 样例输入 #1

```text
1
1
0
```

### 样例输出 #1

```text
0
```

### 样例输入 #2

```text
10
1 3 4 2 3 1 4 2 1 4
0
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
12
8 9 9 4 4 11 11 8 4 9 9 4
10
3 9
1 4
2 9
10 11
7 4
1 8
3 8
6 9
6 8
2 9
```

### 样例输出 #3

```text
8
8
7
7
7
7
7
7
6
6
6
```

## 提示

- $1 \leq N \leq 3000$
- $0 \leq Q \leq 7000$
- $1 \leq X_i \leq N$
- $1 \leq Y_i \leq N$
- $1 \leq A_i \leq N$
- 所有输入值均为整数

### 部分分值任务

题目被分为几个小任务，只有当代码通过该任务的所有测试才会获得分数。总分为所有通过任务分数的累加。

1. (2 分) $N = 1$，$Q = 0$。
2. (11 分) $N \leq 15$，$Q = 0$。
3. (12 分) $A_i \leq 2$，$Y_i \leq 2$。
4. (13 分) $N \leq 250$，$Q = 0$。
5. (18 分) $Q = 0$。
6. (44 分) 无额外限制。

对于第 6 小任务，得分如下：
- 如果 $Q \leq 600$ 的测试用例全部通过，得 24 分。
- 如果 $Q \leq 1500$ 的测试用例全部通过，加 5 分。
- 如果 $Q \leq 2500$ 的测试用例全部通过，加 5 分。
- 如果 $Q \leq 4500$ 的测试用例全部通过，加 5 分。
- 如果全部测试用例都通过，再加 5 分。

### 第三任务提示

在该任务中，无论哪一天，装饰品颜色仅为色 $1$ 和色 $2$。在这种情况下，满足「美观」的排列可以是从左到右交替排列为色 $1, 2, 1, \ldots$，或色 $2, 1, 2, \ldots$。

### 示例解释 1

在此情况下，不需要移除任何装饰品就能达到「美观」状态，所以输出 $0$。

### 示例解释 2

如下图所示，移除 $4$ 个装饰品后，可以达到「美观」状态。

![ ](https://img.atcoder.jp/pakencamp-2019-day3/14d4fc3b6f9bee0f55337ca3d11102a2.png)

该输入示例符合第二个小任务的约束条件。

### 示例解释 3

由于 $Q=10$，因此需输出 $11$ 行结果。

 **本翻译由 AI 自动生成**

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_pakencamp_2019_day3_f クリスマス飾り2

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-04-25 22:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hwpic4x9

> 不是这我真不知道啊。—— 出题人

双倍经验：[P12262](https://www.luogu.com.cn/problem/P12262)。

考察选手的信息检索能力，于是 Chat GPT 拿到了一血，人类倒闭了！！

---

诈骗题，赛时满脑子 dp 所以没过，其实询问可以直接贪心的。

如果你只考虑给定 $x,y$ 的最长交错序列长度，显然是可以砍成若干段后统计是否出现，从而达到 $O(n)$ 复杂度计算的。

于是就可以 $O(n^2)$ 统计初始局面，考虑用桶全部存起来。

然后注意到修改其实只需要改所有与 $c$ 有关的答案，于是对于每一个数字求给定 $x,c$ 的最长交错序列长度，同样做到 $O(n)$，总时间复杂度 $O(qn)$。

**注意**：本题要求的是删除数量。

```cpp
#include<bits/stdc++.h>
using namespace std;
int ans[3005][3005];
int tong[3005];
int flag[3005];
int ret[3005];
int a[3005],n;
void ini(int x){
    for(int i=1;i<=n;i++)
    ret[ans[x][i]]-=2,
    ans[i][x]=ans[x][i]=(tong[i]!=0),
    ret[ans[x][i]]+=2;
}
void solve(int x){
    if(!tong[x]){
        ini(x);
        return;
    }
    for(int i=1;i<=n;i++)
    ret[ans[x][i]]-=2,ans[x][i]=ans[i][x]=0;
    int lst=0;
    memset(flag,-1,sizeof flag);
    for(int i=1;i<=n;i++){
        if(a[i]!=x)continue;
        for(int j=lst+1;j<i;j++)
        if(flag[a[j]]!=lst)
        flag[a[j]]=lst,ans[x][a[j]]+=2;
        for(int j=1;j<=n&&lst==0;j++)
        ans[x][j]+=(ans[x][j]==0);
        lst=i;
    }
    for(int j=lst+1;j<=n;j++)
    if(flag[a[j]]!=lst)
    flag[a[j]]=lst,ans[x][a[j]]++;
    for(int i=1;i<=n;i++)
    ans[i][x]=ans[x][i],ret[ans[x][i]]+=2;
}
int ot(){
    for(int i=n;i;i--)
    if(ret[i])return i;
}
signed main(){
    ios::sync_with_stdio();
    cin.tie(),cout.tie();
    cin>>n;
    ret[0]=n*n;
    for(int i=1;i<=n;i++)
        cin>>a[i],tong[a[i]]++;
    for(int i=1;i<=n;i++)
        solve(i);
    cout<<n-ot()<<'\n';
    int q;
    cin>>q;
    while(q--){
        int k,c;
        cin>>k>>c;
        tong[a[k]]--;
        tong[c]++;
        int flc=a[k];
        a[k]=c;
        solve(c);
        solve(flc);
        cout<<n-ot()<<'\n';
    }
    return 0;
}
```

---

此时就做完了，但是会 TLE，观察其原因其实是调用内存不连续导致的。

```cpp
    for(int i=1;i<=n;i++)
    ret[ans[x][i]]-=2,ans[x][i]=ans[i][x]=0;
```

于是改成这样：

```cpp
    for(int i=1;i<=n;i++)
    ret[ans[x][i]]-=2,ans[x][i]=0;
    for(int i=1;i<=n;i++)ans[i][x]=0;
```

过了。

---

> 原来 A 过的人这么少的原因竟然是出题人把我们当日本人整。—— @[Scean_Tong](https://www.luogu.com.cn/user/725265)

---

