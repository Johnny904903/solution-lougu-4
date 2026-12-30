# AT_abc470_e [ABC470E] Concentration

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc470_e

## 题目描述

Takahashi 正在玩一种类似于记忆配对的单人纸牌游戏。

共有 $2N$ 张牌。每张牌的正面都写有一个数字，背面没有写任何东西。  
对于每一个满足 $1 \leq i \leq N$ 的 $i$，恰好有两张牌上写着 $A_i$（这些 $A_i$ 各不相同）。

Takahashi 按照以下流程玩这个游戏：

- 将 $2N$ 张牌洗牌后面朝下摊开。
- 将 **life** 设为 $L$，**score** 设为 $0$。
- 重复以下步骤，直到 life 变为 $0$ 或桌上没有牌为止：
    - 选一张桌上面朝下的牌，将其翻开，记其数字为 $X$。
    - 再选一张桌上面朝下的牌，将其翻开，记其数字为 $Y$。
    - 如果 $X=Y$，则将这两张牌从桌上移除，得分增加 $X$。
    - 如果 $X\neq Y$，则将这两张牌重新扣下，life 减 $1$。

请在 Takahashi 总是采取最优策略（期望分数最大化）的情况下，求出游戏结束时分数的期望值。

下面是更形式化的描述：

- Takahashi 知道游戏的全部规则。
- Takahashi 知道 $A_1,\dots,A_N$ 的值。
- 记 $B$ 是通过对长度为 $2N$ 的序列 $(A_1,A_1,A_2,A_2,\ldots,A_N,A_N)$ 进行等概率随机排列后得到的序列。
- 起始时，Takahashi 对 $B$ 的内容一无所知。只要他了解了 $B_i$ 的值，就会一直记住。
- life 初始化为 $L$，score 初始化为 $0$，$S = \{1,2,3,\ldots,2N\}$。Takahashi 永远知道这些值。
- 不断重复以下步骤，直至 life 变为 $0$ 或 $S$ 为空：
    - 根据已获得的信息，Takahashi 从 $S$ 中选择一个元素 $i$。
    - $B_i$ 的值被揭示，Takahashi 记住这个信息。
    - 根据已获得的信息（包括 $B_i$ 的值），Takahashi 从 $S\setminus\{i\}$ 中再选一个元素 $j$。
    - $B_j$ 的值被揭示，Takahashi 记住这个信息。
    - 若 $B_i=B_j$，则从 $S$ 中移除 $i$ 和 $j$，并将 $B_i$ 加入到得分中。
    - 若 $B_i\neq B_j$，则 life 减少 $1$。
- Takahashi 总是以最大化期望分数为目标采取最优策略。

## 输入格式

输入为标准输入，格式如下：

$N\ L\ A_1\ A_2\ \dots\ A_N$

## 输出格式

输出答案。  
若你的输出与标准答案的绝对误差或相对误差不超过 $10^{-5}$，则认为是正确的。

## 样例

### 样例输入 #1

```text
3 2
1 2 3
```

### 样例输出 #1

```text
3.8666666667
```

### 样例输入 #2

```text
5 2
2 3 5 7 101
```

### 样例输出 #2

```text
17.8560846561
```

### 样例输入 #3

```text
20 10
10 20 30 40 50 60 70 80 90 100 110 120 130 140 150 160 170 180 190 200
```

### 样例输出 #3

```text
770.7122293087
```

## 提示

### 样例解释 1

游戏可能按如下方式进行。为方便区分六张牌，记为 `A`、`B`、`C`、`D`、`E`、`F`。

- 游戏开始时，life 为 $2$，score 为 $0$。
- 翻开卡牌 `A`，上面写着 $3$。
- 翻开卡牌 `B`，上面写着 $2$。
- 数字不相同，将两张牌重新扣下，life 变为 $1$。
- 翻开卡牌 `C`，上面写着 $3$。
- 翻开卡牌 `A`，上面写着 $3$。
- 数字相同，将两张牌从桌上移除，score 增加 $3$，现在 score 为 $3$。
- 翻开卡牌 `D`，上面写着 $1$。
- 翻开卡牌 `E`，上面写着 $2$。
- 数字不同，将两张牌重新扣下，life 变为 $0$。
- 由于 life 变为 $0$，游戏结束。分数为 $3$。

需要注意的是，在翻开卡牌 `C` 后，Takahashi 可以基于 "已知 `A` 上写着 $3$" 这一信息，选择翻开卡牌 `A`，形成配对。

### 数据范围

- $1 \leq N \leq 200$
- $1 \leq L \leq 200$
- $1 \leq A_1 < A_2 < \dots < A_N \leq 10^5$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc470_e [ABC470E] Concentration

- 作者：ygwlan（UID 747917）
- 发布时间：2026-08-10 19:33
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/ng07hhn6

### 前情提要
你做完了 ABCD。  

你的 F 貌似很对但是错了。

啊怎么还有 15min。  

终究还是要掉分了吗。  
不，我的使命还没有结束！

## 思路
啊我做 F 之前看过 E 了。  
是个期望 dp。  

回顾一下，显然我们要根据目前的信息来进行推理。  
显然我们要翻我们没翻过的。   
我们已知的信息也就是那些我们翻过且没有匹配的牌。  
我们还要知道有多少对我们丝毫不清楚，即多少对的两张牌我们都没有翻过。  

此时我们可以设计一个 $dp_{i,j,k}$ 表示有 $i$ 个生命值，$j$ 对我们丝毫不清楚的牌，$k$ 张我们翻过而且没有匹配的牌。  
显然我们没翻过的牌有 $u=2j+k$。  

---
我们可以翻到与我们知道的且没有匹配的 $k$ 张牌匹配。  
不掉血，贡献为 1。  
概率为 $\frac{k}{u}$。  
我们失去了一张翻过且未匹配的牌。

---
然后就会有 $\frac{2j}{u}$ 的概率没有出现。  
对于下一个牌的情况进行分类讨论。
> 首先可以我们跟刚才的牌匹配，不掉血，贡献为 $1$，概率为 $\frac{1}{u-1}$，损失一对丝毫不清楚的牌，翻过但未匹配的牌不变。

---
> 还可以跟之前的牌匹配，掉 $1$ 滴血，贡献为 $1$，概率为 $\frac{k}{u-1}$，损失一对丝毫不清楚的牌，翻过但未匹配的牌不变。

---
> 最后就是丝毫没有贡献，掉 $1$ 滴血，贡献滚木，概率为 $\frac{2(j-1)}{u-1}$，损失两对丝毫不清楚的牌，翻过但未匹配的牌加二。

---
那么此时我们发现贡献其实贡献的**一次加分操作**，而不是直接的分数。  
一次加分操作的期望加分就是 $\frac{1}{n}\sum_{i=1}^n a_i$，也就是平均值。  

答案就是：
$$\frac{1}{n}dp_{l,n,0}\sum_{i=1}^n a_i$$  
```cpp
#include <bits/stdc++.h>
#define SACRIFICING using
#define THE namespace
#define ROOK std
SACRIFICING THE ROOK;
typedef long long ll;
int n,l;
int a[209];
ll tot;
double dp[409][409][409];
int main(){
	cin>>n>>l;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		tot+=a[i];
	}
	l=min(l,n);
	for(int i=1;i<=l;i++){
		for(int k=0;k<=n;k++){
			dp[i][0][k]=k;
		}
		for(int j=1;j<=n;j++){
			for(int k=0;k<=n-j;k++){
				int u=2*j+k;
				double res=0;
				if(k>0){
					res+=k*1.0/u*(1.0+dp[i][j][k-1]);				
				}
				double sd=(1.0/(u-1))*(1.0+dp[i][j-1][k]);
				if(i>1){
					if(k>0){
						sd+=(1.0*k/(u-1))*(1.0+dp[i-1][j-1][k]);
					}
					if(j>=2){
						sd+=(1.0*(2*(j-1))/(u-1))*dp[i-1][j-2][k+2];
					}
				}
				res+=2.0*j/u*sd;
				dp[i][j][k]=res;
			}
		}
	}
	cout<<fixed<< setprecision(10)<<dp[l][n][0]*1.0/n*tot<<'\n';
	return 0;
}

```
### 后记
不，我的使命……还没有结束！  
离黄 perf 最近的一次。  
离 AK 最近的一次。
![](https://cdn.luogu.com.cn/upload/image_hosting/isifcg8b.png)  
我的 F 因为翻糖然后没了。  
G 的 trick 是我们模拟赛的，但是我没看。  

啊。我的黄 perf——  
啊啊啊啊。（撒泼打滚）  
所以求赞我的 [C](https://www.luogu.com.cn/article/hi9jlvbs)[D](https://www.luogu.com.cn/article/rmhrdniw)[E](https://www.luogu.com.cn/article/ng07hhn6)[F](https://www.luogu.com.cn/article/9vtw0lhc)[G](https://www.luogu.com.cn/article/b6cmhza8) 题解。

---

### 题解 2：ABC470E ！？翻翻？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-08-11 18:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/d7p9xks7

一道 DP 好题，挺 Educational 的。

题目中说每翻一张牌，必定会记住它。又注意到 $N\le 200$，考虑进行**概率 DP**。

首先设计状态。游戏进行到某一种状态时，我们需要知道：

- 当前见过了几张牌；
- 当前持有多少张未配对的单牌；
- 当前还剩多少点生命值。

既然我们需要这些，那么就把它们设计进 DP 状态里面。定义 $dp_{i,j,k}$ 表示当前见过了 $i$ 张牌，持有 $j$ 张未配对的牌，生命值为 $k$ 的概率。

状态设计好了，接下来考虑转移。转移可以一张一张转，也可以两张两张转。假如使用前者，则还需要分讨更多情况，因此我们选择后者。归纳可知，摸两张牌的时候，有 4 种情况：

- 两张牌都没见过。
- 第一张牌没见过，但是第二张牌恰好能和第一张配对。
- 第一张牌就见过了，那么就可以直接消掉。
- 第一张牌没见过，第二张牌见过，那么下次就紧接着消掉第二张牌。

通过状态本身的参数，我们可以分别算出 4 种情况对应的概率。容易证明 4 个概率之和为 $1$。

接下来，对于 4 种情况分别得到状态转移方程：

- 第 1 种：$dp_{i,j,k}\times p_1 \rightarrow dp_{i+2,j+2,k-1}$
- 第 2 种：$dp_{i,j,k}\times p_2 \rightarrow dp_{i+2,j+1,k-1}$
- 第 3 种：$dp_{i,j,k}\times p_3 \rightarrow dp_{i+2,j,k}$
- 第 4 种：$dp_{i,j,k}\times p_4 \rightarrow dp_{i+1,j-1,k}$

其中 $p_c$ 代表第 $c$ 种情况发生的概率。转移的终点出现在 $k=0$ 或 $i=2n$ 时。那么计算期望的时候，拿概率乘上随机选选若干个数的期望得分就行了。

还有一个问题：这个期望得分怎么求？

假如随机选 $x$ 个元素，那么每个元素被选中的概率为 $\frac{x}{n}$，期望就是 $\frac{x}{n}\sum_{i=1}^{n} A_i$。

几个小细节：

- 第 4 种情况只能在 $k\ne 1$ 时发生，否则应该另行转移。
- 第 3 种情况只能在 $j\ne 0$ 时发生。
- 要注意除以 $0$ 的特判。

时间复杂度 $\Omicron(N^2L)$，可以通过。

[AC Submission](https://atcoder.jp/contests/abc470/submissions/78279818)。该代码中也有部分实现细节的解释。

---

### 题解 3：题解：AT_abc470_e [ABC470E] Concentration

- 作者：anke2017（UID 1076971）
- 发布时间：2026-08-11 07:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nigithm4

首先，我们要明确，因为所有牌都是平等的（在游戏中，它们上面的数字不影响游戏过程），所以我们不关心牌上的数字，转而关心牌上的所有数字之和。

那事情就简单了。我们发现目前实际上有用的变量只有以下三个：

1. 目前的血量
2. 目前还有几种不知道任何信息的牌
3. 目前还有几种知道了一张的位置的牌（2 和 3 可以表示出已经成功翻出的牌的数量，因为高桥按最优策略，所以两张都知道的牌会马上被翻出来）

因为数据范围小，我们直接 $dp_{i,j,k}$ 表示出现这种情况的**概率**，最后再钦定只有没血（或者翻完了牌）才能对答案造成贡献即可。具体的转移可以看注释。时间复杂度 $O(n^2m)$。

:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int maxn=1010101;
int a[201];
double dp[201][201][201];
signed main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int n,m;cin>>n>>m;
    int sum=0;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        sum+=a[i];
    }
    //takahashi 的最优策略显然是每次新翻开两张，然后尽可能根据得到的信息匹配
    //于是我们可以拆贡献（因为所有牌是平等的）
    //然后我们令 dp[i][j][k] 表示还有 i 滴血，还有 j 种牌完全不知道信息，k 种牌知道一张的概率
    //然后我们显然等到血为 0 的时候就可以计算贡献了（当然，j=k=0 也可以）
    dp[m][n][0]=1;
    for(int i=m;i;i--)for(int j=n;~j;j--)for(int k=n-j;~k;k--){
        //从 dp[i][j][k] 往后面转移
        //如果他第一次抽到了完全不知道信息的牌，他只能瞎蒙，并且有 1/(2*j-1+k) 的概率撞到大运，变成 j-1,k
        //剩下来的概率会 -1 血，同时有 k/(2*j-1) 的概率得到一种已知一张的另一张，直接 j-1,k
        //注意要特判 i=1 的时候，此时认为他什么也没得到
        //剩下来的概率是得到另一张完全不知道的牌，变成 j-1,k+2
        if(j){
            dp[i][j-1][k]+=(j*2.0/(j*2+k))*(1.0/(j*2-1+k))*dp[i][j][k];//撞大运
            if(i>1)
                dp[i-1][j-1][k]+=(j*2.0/(j*2+k))*((k)*1.0/(j*2-1+k))*dp[i][j][k],
                dp[i-1][j-2][k+2]+=(j*2.0/(j*2+k))*((j*2-2)*1.0/(j*2-1+k))*dp[i][j][k];
            else
                dp[0][j][k]+=(j*2.0/(j*2+k))*((j*2-2+k)*1.0/(j*2-1+k))*dp[i][j][k];
                //这里不严谨，但是考虑到我们计入答案的只有 j+k 的值，所以这样写
        }
        //如果抽到了已知信息的牌，就可以直接令 k-1，变为 j,k-1
        if(k){
            dp[i][j][k-1]+=k*1.0/(j*2+k)*dp[i][j][k];
        }
    }
    double ans=0;
    //把牌抽完了
    for(int i=1;i<=m;i++){
        ans+=sum*dp[i][0][0];
    }
    //人没了
    for(int j=0;j<=n;j++)for(int k=0;k<=n-j;k++)
        ans+=sum*(n-j-k)*1.0/n*dp[0][j][k];
    printf("%.12lf",ans);
    return 0;
}
```
:::

---

### 题解 4：题解：ABC470E Concentration

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2026-08-09 09:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6n7hdvzs

# 思路
考虑最优策略是怎么样的。
*   **第一步**：翻开一张未知的牌，设数字为 $X$。
    * 若 $X$ 已经出现过，则第二步直接翻已知的牌，得分 $+1$，生命不变。
    * 若 $X$ 尚未出现过，则进入第二步。
*   **第二步**：翻开一张未知的牌，设数字为 $Y$。
    * 若 $Y = X$，得分 $+1$，生命不变。
    * 若 $Y$ 已经出现过，生命 $-1$，若生命值不为 $0$，则继续翻这两张数字为 $Y$ 的牌，得分 $+1$。
    * 若 $Y$ 尚未出现过，生命 $-1$。

根据上述策略，设 $dp_{i,j,k,0/1}$ 为已经翻开了 $i$ 张牌，其中配对了 $j$ 组，剩余生命值为 $k$，下一回合要进行第一步/第二步的概率。则当前未翻开牌的个数为 $2n-i$，已翻开但未配对的牌的个数为 $i-2j$，初始 $dp_{0,0,L,0}=1$，其余为 $0$，由上述策略可以列出转移式。  
*  $dp_{i + 1,j + 1,k,0}\gets dp_{i + 1,j + 1,k,0}+dp_{i,j,k,0}\times\frac{i - 2j}{2n-i}$。
*  $dp_{i + 1,j,k,1}\gets dp_{i + 1,j,k,1}+dp_{i,j,k,0}\times\frac{2n-i-(i - 2j)}{2n-i}$。
*  $dp_{i + 1,j + 1,k,0}\gets dp_{i + 1,j + 1,k,0}+dp_{i,j,k,1}\times\frac{1}{2n-i}$。
*  若 $k > 1$，$dp_{i + 1,j + 1,k - 1,0}\gets dp_{i + 1,j + 1,k - 1,0}+dp_{i,j,k,1}\times\frac{i-2j-1}{2n-i}$。
*  若 $k = 1$，$dp_{i + 1,j,k - 1,0}\gets dp_{i + 1,j,k - 1,0}+dp_{i,j,k,1}\times\frac{i-2j-1}{2n-i}$。
*  $dp_{i + 1,j,k - 1,0}\gets dp_{i + 1,j,k - 1,0}+dp_{i,j,k,1}\times \frac{2n-i-(i-2j)}{2n-i}$。

由对称性可知，总分的期望等于平均牌的面值乘以期望配对的次数，设 $ave=\frac{1}{n}\sum a_i$。则  
$$ans = \sum_{i = 1}^{2n}\sum_{j = 1}^ndp_{i,j,0,0}\times j\times ave+\sum_{j = 1}^n\sum_{k = 1}^m dp_{2n,j,k,0}\times j\times ave$$
时间复杂度：$O(n^2L)$。
# 代码
```
#include<iostream>
using namespace std;
#define ld long double
int read() {
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N = 210;
int n,m;
int a[N];
ld dp[2 * N][N][N][2],ave;
int main() {
    n = read(),m = read();
    for (int i = 1; i <= n; i++) {
        a[i] = read();
        ave += a[i];
    }
    ave /= n;
    dp[0][0][m][0] = 1;
    ld ans = 0;
    for (int i = 0; i < 2 * n; i++) {
        for (int j = 0; 2 * j <= i; j++) {
            for (int k = 1; k <= m; k++) {
                dp[i + 1][j + 1][k][0] += dp[i][j][k][0] * (i - 2 * j) / (2 * n - i);
                dp[i + 1][j][k][1] += dp[i][j][k][0] * (2 * n - i - (i - 2 * j)) / (2 * n - i);
                dp[i + 1][j + 1][k][0] += dp[i][j][k][1] / (2 * n - i);
                if (k > 1) {
                    dp[i + 1][j + 1][k - 1][0] += dp[i][j][k][1] * (i - 2 * j - 1) / (2 * n - i);
                }
                else {
                    dp[i + 1][j][k - 1][0] += dp[i][j][k][1] * (i - 2 * j - 1) / (2 * n - i);
                }
                dp[i + 1][j][k - 1][0] += dp[i][j][k][1] * (2 * n - i - (i - 2 * j)) / (2 * n - i);
            }
        }
    }
    for (int i = 1; i <= 2 * n; i++) {
        for (int j = 1; 2 * j <= i; j++) {
            ans += dp[i][j][0][0] * j * ave;
        }
    }
    for (int j = 1; j <= n; j++) {
        for (int k = 1; k <= m; k++) {
            ans += dp[2 * n][j][k][0] * j * ave;
        }
    }
    printf("%.15Lf\n",ans);
    return 0;
}
```

---

### 题解 5：题解：AT_abc470_e [ABC470E] Concentration

- 作者：ShanLing（UID 566353）
- 发布时间：2026-08-10 08:12
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/85fb31d0

这好像是我第一次 abc 在场上没有过 E？（思路是对的，但是代码半天调不过。）

## 思路

先考虑什么样的策略才是最优的。

将场上的牌分为两类：已知数字的和未知数字的。对于已知数字的牌，其中一定没有两张相同数字的，因为相同数字的牌可以提前消掉，获得价值并且不消耗生命值。

然后考虑每一次如何选牌：第一张一定选未知数字的，这样第二张就可以根据第一张的结果来选择。如果第一张选的数字出现在了已知牌中，就将它们配对，这一轮就结束了；如果第一张选的数字没有出现过，就只能再抽一张未知牌，这样会有三种情况：

1. 第一张和第二张数字相同，可以直接消去。
2. 第二张和已知数字的某一张牌数字相同，那这一轮仍然是匹配失败的，但是下一轮（如果还有生命值的话）就可以将这两张牌匹配，以保证已知牌中没有相同数字的。
3. 第二张和前面的牌数字都不同，那没办法，只能继续选。

这就是最优策略了。但是还剩下一个问题：不同牌的价值不同，如何计算价值呢？容易发现上面的决策不受牌价值的影响，都是能匹配就尽量匹配（反正匹配成功不需要代价），而第一次摸到什么数字是随机的，因此可以将每次的价值都视为任选一张牌的期望价值，即 $\frac{\sum_{i=1}^n A_i}{n}$。

理清楚思路后，代码实现就很好想了（然而并不好写！）。设 $f[i][j][k]$ 表示从有 $i$ 张未知牌，$j$ 张已知牌，剩$k$ 点生命值的情况操作到游戏结束的期望分数，初始状态为 $f[N*2][0][L]$，按上述策略转移即可。实际写代码时，写成记忆化搜索的形式比较方便，不用考虑太多的边界条件。

时空复杂度都为 $O(N^2L)$，细节请看代码和注释。

## 代码
```
#include <bits/stdc++.h>
using namespace std;
const int N=205;

int n,m;
double v,f[N*2][N][N];//f[i][j][k]：有i张不确定，j张确定，生命为k的最大得分期望

double dfs(int x,int y,int z)
{
    if(x<=0||y<0||z<=0||y>n)//边界
        return 0;
    if(f[x][y][z]!=-1)//记忆化
        return f[x][y][z];
    f[x][y][z]=0;
    double p=1.0*y/x;//p 表示第一次抽取的数字在已知数字中的概率
        f[x][y][z]=p*(dfs(x-1,y-1,z)+v);//第一次抽到已知数字
    if(x>1)//再判一次边界，防止除以 0 或通过非法情况加上 v
    {
        f[x][y][z]+=(1-p)*1.0/(x-1)*(dfs(x-2,y,z)+v);//两次抽到的数字相同
        if(z>1)//如果这次扣完血直接死了，就不能再匹配了
            f[x][y][z]+=(1-p)*1.0*y/(x-1)*(dfs(x-2,y,z-1)+v);//第二次抽到已知数字
        f[x][y][z]+=(1-p)*(1-1.0*(y+1)/(x-1))*dfs(x-2,y+2,z-1);//都没有重复的
    }
    return f[x][y][z];
}

int main()
{
    scanf("%d%d",&n,&m);
    for(int i=1;i<=n;i++)
    {
        int x;
        scanf("%d",&x);
        v+=x;
    }
    v/=n;//计算期望得分
    for(int i=0;i<N*2;i++)
        for(int j=0;j<N;j++)
            for(int k=0;k<N;k++)
                f[i][j][k]=-1;
    printf("%.10lf",dfs(n*2,0,m));
    return 0;
}
```

---

### 题解 6：题解：AT_abc470_e [ABC470E] Concentration

- 作者：2huk（UID 748509）
- 发布时间：2026-08-23 09:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jg4yr9mf

E 是这场最难题？

考虑高桥的最优策略。设 $S$ 表示高桥已经翻开过的且**还没匹配**的牌构成的集合。那么一轮操作中：

- 高桥先翻开任意一张没翻开过的牌，发现上面写着 $i$。
  - 如果 $i \in S$，就代表 $i$ 的另一张牌高桥之前看到过。将这张牌翻开即可。得分加 $i$。
  - 否则高桥再翻开任意一张没翻开的牌 $j$。
    - 如果 $i=j$。那么运气很好，得分直接加 $i$。
    - 否则，如果此时生命值 $=1$，游戏会当场结束。
    - 否则，生命值减一。
      - 如果 $j \in S$，那么在下一轮操作中高桥会直接翻开这两张 $j$。得分加 $j$。我们可以将这两轮看成一轮。
      - 否则，输麻了，将 $i,j$ 都加入 $S$ 中。

考虑求出 $f_i$ 表示在执行最优策略下，生命值到 $0$ 或翻开所有牌之前，期望能赢几轮。显然如果在任何一轮赢了，期望得分都是 $\frac{\sum a_i}n$ 即 $a$ 的平均数，设为 $\bar a$。那么答案就是 $\sum f_i \times \bar a \times i$。

考虑 dp 出 $f_i$。模拟上面的过程，设 $dp_{i,j,k}$ 表示高桥已经翻开过 $i$ 张牌，已经翻开过的且还没匹配的牌有 $j$ 张，且当前生命值为 $k$。按照上述策略转移即可。最终 $f_j = \sum_{i=n \vee k=0} dp_{i,i-2j,k}$。

---

### 题解 7：题解：AT_abc470_e [ABC470E] Concentration

- 作者：Trent900（UID 1145280）
- 发布时间：2026-08-10 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qna3tc3a

概率模板题，但是感觉概率属于不怎么熟的一块。

首先考虑一下最优策略：在不知道的牌里随便开一张，如果这张之前见过，那么直接配对。如果没见过，再随便开一张。

这个过程其实可以看作在集合内的操作，数的顺序是无关紧要的。所以这其实等价于 $a_i \leftarrow \overline{a}$。这样所有元素的值就一样了，不需要状压了。

::::info[简要证明]

后来简单想了一下。

对于任意一个末尾状态（就是 $i = 0$ 或者 $j = n$），所有 $n$ 中选择 $j$ 对情况得分权重其实是一样的。所以平均是正确的。

说的有点抽象了。

::::

设计 DP 状态 $f(i,j,k)$ 代表剩余 $i$ 条命，已经配对 $j$ 对，已经知道但没配对 $k$ 张的期望得分。我们只需要按照最优策略暴力转移即可。

细节：概率题一般记忆化搜索更好写，记得死亡要在得分前判定。

BTW，这场 C 评绿我还是很惊讶的。

---

### 题解 8：题解：AT_abc470_e [ABC470E] Concentration

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-10 16:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zo5t7t5z

## 题意简述

有一种游戏，桌上有 $2n$ 张牌，有 $n$ 个数 $a_1 < a_2 < \dots < a_n$，桌面上每个数的牌恰有两张且无法看到牌上的数字 。初始生命值为 $l$，每次操作依次选择两张牌并查看其背面的数 $x,y$（在选 $y$ 之前可以知道 $x$）。

- 若 $x = y$，获得 $x$ 的得分，去除这两张牌。
- 否则，生命值减少 $1$，放回这两张牌。

假定你看完牌后可以一直记住牌上的数，且牌的位置不变。问在最优策略下期望的得分是多少。$n,l \le 200$。

## 最优策略

根据贪心，应当立即配对已知可以配对的对，因为这样可以在不掉血的情况下得分。这一步过后，已知的牌上的数字两两不相等。若我们翻一张已知牌，我们无法得到更多信息，故最好的策略是翻一张未知牌，设得到 $x_0$。

- 情况 1：若正好有一张已知牌上的数是 $x_0$，则我们直接翻这两张牌，得分 $x_0$ 且不掉血。
- 否则，翻出一张已知牌配对的概率为 $0$，不如翻出一张未知牌 $y_0$。
  - 情况 2.1：若 $x_0 = y_0$，得分 $x_0$ 且不掉血。
  - 情况 2.2：否则，若正好有一张已知牌上的数是 $y_0$，我们应当在下一回合直接翻这两张牌，得分 $y_0$ 且掉一点血。
  - 情况 2.3：否则，这两张牌都变为已知。

## 代码实现

考虑 DP，设 $dp_{i,s,t}$ 表示当前局面下，剩余 $i$ 点血，$s$ 张牌已知，$t$ 张牌还未知。由于匹配的牌一定是两两配对的，故 $t$ 张牌中的数去掉 $s$ 张牌中的数后一定可以两两配对。故出现情况 1 的概率是 $p_1 = \frac{s}{t}$；情况 2.1 的要在 $\frac{t-s}{t}$ 的概率下在选完第一个后剩下的 $t - 1$ 个数中选择对应的一个，概率为 $p_{2.1} = \frac{t-s}{t} \times \frac{1}{t-1}$；情况 2.2 则是要在剩余的 $t-1$ 个中选到已知的 $s$ 个之一，的概率是 $p_{2.2} = \frac{t-s}{t} \times \frac{s}{t-1}$；情况 2.3 的概率则是 $\frac{t-s}{t}$ 减去情况 2.1 和 2.2 的概率，为 $\frac{t-s}{t} - p_{2.1} - p_{2.2}$。

由选取的随机性且上述策略和牌上的数无关，每次获得 $a_i$ 的得分的概率均为 $\frac{1}{n}$，期望为 $avg = \frac{\sum_{i=1}^n a_i}{n}$。根据上述分析，不难得到 DP 转移方程：

$$
dp_{i,s,t} = \frac{s}{t} (dp_{i,s-1,t-1} + avg) + \frac{t-s}{t(t-1)} (dp_{i,s,t-2} + avg) + \frac{(t-s)s}{t(t-1)} (dp_{i-1,s,t-2} + avg) [i > 1] + \frac{(t-s)(t-s-2)}{t(t-1)} dp_{i-1,s+2,t-2}
$$

边界条件是没血的时候 $dp_{0,s,t} = 0$ 和取完的时候 $dp_{i,s,0} = \frac{s \times avg}{2}$，初始状态是 $dp_{l,0,2n}$。转移是 3d-0d 的，时间复杂度 $O(n^2 l)$。

## 代码

本题 corner case 比较多，注意 $s > t$ 是不合法状态且避免除以 $0$ 的情况发生。~~官解说的记忆化卡常是假的。~~

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, l;
double dp[207][407][407];
double a, avg;
double get_dp(int i, int s, int t) { // 记忆化搜索
  if (i == 0 || s > t)
    return 0;
  if (t == 0)
    return (s / 2.0) * avg;
  if (dp[i][s][t] >= -0.5)
    return dp[i][s][t];
  double ans = 0;
  if (t > 0)
    ans += (double)s / t * (get_dp(i, s - 1, t - 1) + avg);
  if (t >= 2)
    ans += (double)(t - s) / (t * (t - 1)) * (get_dp(i, s, t - 2) + avg);
  if (t >= 2 && i > 1)
    ans +=
        (double)(t - s) * s / (t * (t - 1)) * (get_dp(i - 1, s, t - 2) + avg);
  if (t >= 2)
    ans += (double)(t - s) * (t - s - 2) / (t * (t - 1)) *
           get_dp(i - 1, s + 2, t - 2);
  return dp[i][s][t] = ans;
}
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> l;
  for (int i = 1; i <= n; i++) {
    cin >> a;
    avg += a;
  }
  avg /= n;
  for (int i = 0; i <= l; i++)
    for (int s = 0; s <= (n << 1); s++)
      fill(dp[i][s], dp[i][s] + (n << 1) + 1, -1);
  cout << fixed << setprecision(9) << get_dp(l, 0, n << 1) << '\n';
}
```

---

### 题解 9：题解：AT_abc470_e [ABC470E] Concentration

- 作者：sutiancheng（UID 1087520）
- 发布时间：2026-08-10 15:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mm6eqhow

注意到 $a_i$ 的值并不重要，因为一旦遇到两个一样的就肯定会拿。考虑 $dp$ 求解。

设 $dp_{i,j,k}$ 为剩 $i$ 条命，场上还剩 $j$ 对卡片，目前知道 $k$ 个卡片的值的拿走卡片对数的期望值。实际上，$i=0$ 时，$dp_{i,j,k}=n-j$，因为拿走了 $n-j$ 对卡片。考虑每次拿卡片的过程。此时有 $2\times j-k$ 张卡片。拿第一张卡片时，有 $\frac{k}{2\times j-k}$ 的几率拿到已知卡片，此时拿另一张配对卡片，转移至 $dp_{i,j-1,k-1}$。拿到未知卡片时，还有 $2\times j-k-1$ 张卡片。拿第二张卡片时，有 $\frac{1}{2\times j-k-1}$ 的几率拿到与第一张卡片配对的卡片，转移至 $dp_{i,j-1,k}$。有 $\frac{k}{2\times j-k-1}$ 的几率拿到与已知卡片配对的卡片，下次必将两个配对的卡片消掉，转移至 $dp_{i-1,j-1,k}$。（$i=1$ 时为 $n-i$，因为没有命消掉卡片），其余转移至 $dp_{i-1,j,k+2}$。

综上，$dp_{i,j,k} = \begin{cases}
\frac{k}{2\times j-k}\times dp_{i,j-1,k-1}+\frac{2\times j-2\times k}{2\times j-k}\times(\frac{1}{2\times j-k-1}\times dp_{i,j-1,k}+\frac{2\times j-k-2}{2\times j-k-1}\times (n-i) )& ,\text{i=1}\\
\frac{k}{2\times j-k}\times dp_{i,j-1,k-1}+\frac{2\times j-2\times k}{2\times j-k}\times(\frac{1}{2\times j-k-1}\times dp_{i,j-1,k}+\frac{k}{2\times j-k-1}\times dp_{i-1,j-1,k}+\frac{2\times j-2\times k-2}{2\times j-k-1}\times dp_{i-1,j,k+2})& ,i\ne 1
\end{cases}$

然后就解决这道题了。$ANS=dp_{L,N,0}\times \frac{\sum\limits_{i=1}^NA_i}{N}$，复杂度为 $O(N^2\times L)$。

代码很简单就不放了。

---

### 题解 10：题解：AT_abc470_e [ABC470E] Concentration

- 作者：AKCoder（UID 1753377）
- 发布时间：2026-10-24 10:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/thq3e7k6

由于只要发现一对，就应该立即拿走，并且非没有已知配对时，优先翻未知牌，才能获得新东西。

所以我们只要考虑成功匹配的期望对数就行，答案为 

$$
\dfrac{\sum_{i=1}^n a_i}{n} E(x)
$$

其中 $E(x)$ 为期望对数。

设 $dp(i,j,k)$ 表示生命值为 $i$，有 $j$ 对没见过的牌，$k$ 张见过但没被匹配的期望对数。

令 $u=2j+k$，即没被匹配的牌的个数。

第一张牌恰好能与之前的匹配的时候，可以有 $\dfrac{k}{u}$ 的概率能够选中，可以从 $dp(i,j,k -1)$ 转移过来。

否则考虑第二章牌，这一部分乘上 $\dfrac{2j}u$ 的概率：

- 能和第一张匹配，有 $\dfrac1{u-1}$ 的概率，可以从 $dp(i,j-1,k)$ 转移过来。

- 能和之前的某张已牌的配对：有 $\dfrac{k}{u-1}$ 的概率，可以从 $dp(i-1,j-1,k)$ 转移过来。

- 其他完全未知的牌：有 $\dfrac{2j-2}{u-1}$ 的概率，可以从 $dp(i-1,j-2,k+2)$ 转移过来。

初始状态就是 $dp(i,0,k)=k$。

```cpp

#include <bits/stdc++.h>

using namespace std;

const int N = 200 + 7;

int n, L;
int a[N];
double dp[N][N][N];

int main() {
    scanf("%d%d", &n, &L);
    double sum = 0;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        sum += a[i];
    }
    L = min(L, n);
    for (int l = 1; l <= L; l++) {
        for (int k = 0; k <= n; k++) {
            dp[l][0][k] = k;
        }
        for (int j = 1; j <= n; j++) {
            for (int k = 0; k <= n - j; k++) {
                int u = 2 * j + k;
                double res = 0;
                if (k > 0) {
                    res += (double)k / u * (1 + dp[l][j][k - 1]);
                }
                double t = (1 + dp[l][j - 1][k]) / (u - 1);
                if (l > 1) {
                    t += (double)k / (u - 1) * (1 + dp[l - 1][j - 1][k]);
                    t += (double)(2 * (j - 1)) / (u - 1) * dp[l - 1][j - 2 >= 0 ? j - 2 : 0][k + 2];
                }
                res += (double)(2 * j) / u * t;
                dp[l][j][k] = res;
            }
        }
    }
    printf("%.10lf\n",(double)sum / n * dp[L][n][0]);
    return 0;
}

```

---

### 题解 11：题解：AT_abc470_e [ABC470E] Concentration

- 作者：ljk8886（UID 809979）
- 发布时间：2026-09-01 19:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sghf4sba

考虑 dp。注意到 $n \le 200$，那我们大胆地设计一下状态。考虑转移时，我们需要什么条件。首先肯定要记录血量。我们观察一下样例解释，发现可以基于我们已知的信息跟已有的卡牌配对，所以我们需要记录一下没翻开过和翻开过的卡片即有多少个数字没被翻开过和有多少张牌被翻开过但还未匹配。那我们得到了状态：$dp_{i, j, k}$ 表示当前还剩 $i$ 点血量，有 $j$ 个数字没被翻开过也就是 $j$ 对牌，有 $k$ 张牌被翻开过但还未匹配的状态下最大化的期望分数。记 $t = 2j + k$ 表示有多少张牌还没匹配。

考虑初始状态。我们可以假装翻了 $k$ 次第一张牌即获得了 $k$ 张已知的牌，这样相当于做了 $k$ 次贡献。

考虑转移。我们模拟一下题目的过程。我们翻开第一张牌后，有两种情况：

- 有已知的牌可以匹配，那就直接匹配因为不掉血肯定是优的。这种情况的概率是 $\frac{k}{t}$，因为有 $k$ 张牌已知。有转移方程：$dp_{i, j, k} \leftarrow \frac{k}{t} \times (dp_{i, j, k - 1} + 1)$，表示少了一张已知的牌。
- 没有已知的牌可以匹配，这种情况的概率是 $\frac{2j}{k}$，因为有 $2j$ 张牌未知。那接下来我们肯定是随机打开一张没有打开过的牌，这里需要分类讨论一下：
 
  - 正好翻到了相同的牌，概率是 $\frac{1}{t - 1}$，因为之前翻开了一张牌。有转移方程：$dp_{i, j, k} \leftarrow \frac{2j}{k} \times \frac{1}{t - 1} \times (dp_{i, j - 1, k} + 1)$，表示少了一对未知的牌。
  - 这张牌是已知的牌，概率是 $\frac{k}{t - 1}$。有转移方程：$dp_{i, j, k} \leftarrow \frac{2j}{k} \times \frac{k}{t - 1} \times (dp_{i - 1, j - 1, k} + 1)$，表示掉了一滴血，少了一对未知的牌，而这张牌跟匹配掉的牌抵消，所以 $k$ 不变。
  - 这张牌是未知的牌，概率是 $\frac{2(j - 1)}{t - 1} = \frac{2j - 2}{t - 1}$，因为翻开第一张牌时就少了一对未知的牌。有转移方程：$dp_{i, j, k} \leftarrow \frac{2j}{k} \times \frac{2j - 2}{t - 1} \times dp_{i - 1, j - 2, k + 2}$，表示掉了一滴血，少了两对未知的牌，多了两张已知的牌。


考虑答案统计。为了好统计，我们钦定掉完血才算结束，所以我们不要多余的血量，而最坏情况下我们只需要 $n$ 滴血，所以 $L \leftarrow \min(n, L)$。最终的状态肯定是 $dp_{L, n, 0}$。但我们上面的转移方程把每次的贡献都当成 $1$ 了，所以我们最后要乘上每次的实际贡献。因为每张牌都是一样的，所以贡献就是 $\frac{1}{n} \sum_{i = 1}^{n} a_i$，也就是所有数的平均数。

时间复杂度 $\mathcal{O}(n ^ 3)$。

```cpp
#include <bits/stdc++.h>
#define ft first
#define sd second
#define endl '\n'
#define pb push_back
#define md make_pair
#define gc() getchar()
#define pc(ch) putchar(ch)
#define umap unordered_map
#define pque priority_queue
using namespace std;
typedef double db;
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 bint;
typedef pair<int, int> pii;
typedef pair<pii, int> pi1;
typedef pair<pii, pii> pi2;
const ll INF = 0x3f3f3f3f;
const db Pi = acos(-1.0);
inline ll read()
{
	ll res = 0, f = 1; char ch = gc();
	while (ch < '0' || ch > '9') f = (ch == '-' ? -1 : f), ch = gc();
	while (ch >= '0' && ch <= '9') res = (res << 1) + (res << 3) + (ch ^ 48), ch = gc();
	return res * f;
}
inline void write(ll x)
{
	if (x < 0) x = -x, pc('-');
	if (x > 9) write(x / 10);
	pc(x % 10 + '0');
}
inline void writech(ll x, char ch) { write(x), pc(ch); }
const int N = 2e2 + 5;
db dp[N][N][N];
int a[N];
void Add(db &a, db b) { a += b; }
int main()
{
	int n = read(), L = read();
	for (int i = 1; i <= n; i++) a[i] = read();
	int sum = 0;
	for (int i = 1; i <= n; i++) sum += a[i];
	db avg = 1.0 * sum / n;
	L = min(n, L);
	for (int i = 1; i <= L; i++) for (int k = 0; k <= n; k++) dp[i][0][k] = k;
	for (int i = 1; i <= L; i++)
	{
		for (int k = 0; k <= n; k++) dp[i][0][k] = k;
		for (int j = 1; j <= n; j++)
		{
			for (int k = 0; k <= n - j; k++)
			{
				int t = 2 * j + k;
				if (k) Add(dp[i][j][k], 1.0 * k / t * (dp[i][j][k - 1] + 1));
				Add(dp[i][j][k], (2.0 * j / t) * (1.0 / (t - 1)) * (dp[i][j - 1][k] + 1));
				if (i > 1)
				{
					if (k) Add(dp[i][j][k], (2.0 * j / t) * (1.0 * k / (t - 1)) * (dp[i - 1][j - 1][k] + 1));
					if (j >= 2) Add(dp[i][j][k], (2.0 * j / t) * (1.0 * (2 * j - 2) / (t - 1)) * dp[i - 1][j - 2][k + 2]);
				}
			}
		}
	}
	printf("%.10lf", dp[L][n][0] * avg);
	return 0;
}

```

---

### 题解 12：题解：AT_abc470_e [ABC470E] Concentration

- 作者：int4399（UID 977901）
- 发布时间：2026-08-10 14:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/orqa06co

期望好题。赛时被题面长度给吓到了。

题意：有 $2n$ 张卡片，第 $i$ 种卡片有 $2$ 张。每种卡片配对的收益是 $a_i$，你每次轮流选两张翻开查看，如果没配上对就掉一点血，你一共有 $L$ 点血；配上了就获得对应的收益并移除两张牌。假如你能记住之前翻过的牌，问你的期望收益，假如你绝对聪明。

显然所有卡除了权值完全等价，又因为所有卡权值非负，在你能选的情况下你一定会选，所以我们可以钦定所有卡片权值相等，为 $1$，最后令答案乘上 $\sum\limits_{i=1}^n a_i\times \frac 1 n$ 即可。

考虑怎么求权值相等的答案。我们把卡片分为三类：已经掀开过的、未被掀开过的、已经配完对的，显然知道前两个的数量可以唯一确定第三类，我们记有 $c_0$ 对未被掀开，$c_1$ 张已被掀开，则已配好 $2n-2c_0-c_1$ 张。

记 $f_{l,c_0,c_1}$ 表示剩 $l$ 点血，剩下的卡牌状态同上时的期望，转移的情况是好想的，枚举这一轮的操作。

```
#include <bits/stdc++.h>
using namespace std;
const int N=205;
int n,l,sum,vis[N][N][N*2];
double dp[N][N][N*2],ans;
double dfs(int l,int c0,int c1){//还剩L滴血,有c0对牌未知,c1张牌已知 
    if(!l) return 0;
    if(!c0&&!c1) return 0;
    if (vis[l][c0][c1]) return dp[l][c0][c1];
    vis[l][c0][c1]=1;
    if(!c0) return dp[l][c0][c1]=1.0+dfs(l,0,c1-1);
	int U=2*c0+c1;double ans=0; 
    if(c1>0) ans+=c1*1.0/U*(1.0+dfs(l,c0,c1-1));//翻老的配对  
    double p2=2.0*c0/U,e2=0;int U2=U-1,rest=U2-1-c1;//翻新的 
    e2+=1.0/U2*(1.0+dfs(l,c0-1,c1));//翻新的配上了新的 
    if(c1>0&&l>1) e2+=1.0*c1/U2*(1.0+dfs(l-1,c0-1,c1));//翻新的发现是旧的，下一步一定配这一对
    if(rest>0) e2+=1.0*rest/U2*dfs(l-1,c0-2,c1+2);//又翻了一张新的 
	return dp[l][c0][c1]=ans+p2*e2;
}int main(){
    cin>>n>>l;
    for(int i=1,a;i<=n;i++) cin>>a,sum+=a;
    return printf("%.12lf",dfs(l,n,0)*sum/n),0;
}
```

---

