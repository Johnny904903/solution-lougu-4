# AT_abc463_f [ABC463F] Senshuraku

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 组合数学, 排列组合, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc463_f

## 题目描述

一场有 $2N$ 个人的锦标赛正在进行。从现在开始，每位选手将恰好进行一场比赛。在剩余的 $N$ 场比赛中，第 $i(1 \leq i \leq N)$ 场比赛将在第 $2i-1$ 位和第 $2i$ 位选手之间进行。

在每场比赛中，两位选手中的其中一位将会获胜而另一位将会失败。每场比赛的胜负相互独立，并且每位选手获胜的概率均为 $\dfrac12$。

在最后 $N$ 场比赛开始之前，第 $i(1 \leq i \leq 2N)$ 位选手获胜了 $A_i$ 次。所有比赛结束后，将从获胜场数最多的选手中等概率随机选出冠军，且该选择与之前的比赛结果独立。

对于第 $1$、第 $2$、$\ldots$、第 $2N$ 位选手，求出该选手获得冠军的概率，对 $998244353$ 取模。

:::info[对 $998244353$ 取模的概率的定义]
可以证明所求概率总是有理数。并且，在本问题的约束下，可以证明当该有理数表示为最简分数 $\frac PQ$ 时，有 $ Q {{}\not\equiv{}} 0 \pmod{998244353}$，因此，存在唯一的整数 $R$ 满足 $ R \times Q \equiv P \pmod{998244353}, 0 \leq R \lt 998244353 $。$R$ 即为所求。
:::

## 输入格式

第一行一个整数 $N$。

接下来 $N$ 行，第 $i$ 行包括两个用空格隔开的整数 $A_{2i-1},A_{2i}$。

## 输出格式

输出一行 $2N$ 个用空格隔开的整数，第 $i$ 个数为第 $i$ 位选手获得冠军的概率。

## 样例

### 样例输入 #1

```text
4
1 2
3 4
2 3
1 4
```

### 样例输出 #1

```text
0 0 259959467 883862188 0 967049217 0 883862188
```

### 样例输入 #2

```text
6
0 0
0 0
0 0
0 0
0 0
0 0
```

### 样例输出 #2

```text
582309206 582309206 582309206 582309206 582309206 582309206 582309206 582309206 582309206 582309206 582309206 582309206
```

### 样例输入 #3

```text
10
18 17
16 18
18 16
16 16
17 17
16 16
17 16
17 18
16 16
17 18
```

### 样例输出 #3

```text
357877533 151989635 0 357877533 357877533 0 0 0 575116994 575116994 0 0 597386855 0 151989635 357877533 0 0 151989635 357877533
```

## 提示

### 样例 1 解释

例如，在以下情况中，第三位选手会获得冠军：

- 如果第三位选手在第二场比赛中获胜，第五位选手在第三场比赛中获胜，第七名选手在第四场比赛中获胜，则第三位选手成为冠军的概率为 $\dfrac13$。
- 如果第三位选手在第二场比赛中获胜，第六位选手在第三场比赛中获胜，第七位选手在第四场比赛中获胜，则第三位选手成为冠军的概率为 $\dfrac14$。

因此，第三位选手成为冠军的概率为 $\dfrac18\times\dfrac13+\dfrac18\times\dfrac14=\dfrac7{96}$。由于 $259959467\times96\equiv7\pmod{998244353}$，所以第三位选手成为冠军的概率在模 $998244353$ 意义下为 $259959467$。

每位选手成为冠军的概率分别是 $0,0,\dfrac7{96},\dfrac{43}{96},0,\dfrac3{96},0,\dfrac{43}{96}$。因此，输出 `0 0 259959467 883862188 0 967049217 0 883862188`。

### 样例 2 解释

注意目前可能没有人获胜过。

根据对称性，每位选手都有 $\dfrac{1}{12}$ 的可能获得冠军。

### 数据范围

+ $1 \le N \le 2 \times 10^5$
+ $0 \le A_i < 2N(1 \le i \le 2N)$

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_abc463_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-21 13:59
- 点赞：29
- 原文链接：https://www.luogu.com.cn/article/mn5v6s8j

啊啊啊啊啊啊啊啊这什么题啊。这是题吗啊啊啊啊啊啊啊啊。

啊啊啊啊啊啊怎么回事我咋不到 $70$ 分钟自己做出来了，我赛时怎么没切啊啊啊啊啊啊。

啊啊啊啊啊啊啊不会吧怎么 kenkooo 评分 *2127 啊，怎么是黄色的，那我怎么做出来的，这对吗啊啊啊啊啊啊啊。

---

观看本篇题解前你要做好心理准备，**因为定义的变量名可能会不知所云喵**，且会定义较多个变量。

以及，**不排除本人做复杂了的情况**，所以建议浏览题解区所有题解后再选择一篇进行阅读喵。

~~我不会告诉你后记处有彩蛋的。~~

## 思路分析

首先令 $max = \max a_i$，不难发现最后的赢家的获胜场数 $a'_i$ **只有可能是 $max$ 或 $max+1$**。也就是说，所有 $a_i$ 可以分为三类：

- $max$；
- $max-1$；
- $0$（将所有 $< max-1$ 的 $a$ 值都视作 $0$）。

不过这个分类没什么用就对了……

以及令 $1 \le i \le n$ 的 $a_{2i-1}$ 和 $a_{2i}$ 为“一组”选手。

接下来需要定义很多后续要用到的变量，请逐个记住它们的含义，否则后面讲解的时候你可能会一头雾水喵。

- $cntmax$：表示**含有 $max$ 的组数**，或可当做 $a_i = max$ 的个数，但若一组选手的 $a$ 值都是 $max$ **只计一个**。
- $cxx$：表示**两位选手都是 $max$ 的组数**。
- $cax$：表示**两位选手的实力值为无序对 $(max-1,max)$ 的组数**。
- $clos$：表示**含有 $max-1$ 的组数**，或可当做 $a_i = max-1$ 的个数，但若一组选手的 $a$ 值都是 $max-1$ **只计一个**。
- $cll$：表示**两位选手都是 $max-1$ 的组数**。

定义了这么多~~乱七八糟的~~变量后，就要开始大力分讨解决问题了。

具体地，我们将答案分为两大类：$\max a'_i$ 为 $max+1$ 和 $max$ 的，其中前者较为简单。

### $\max a'_i = max+1$

在这类情况中，分类为 $0$ 和 $max-1$ 的选手**没有任何获胜的希望**，只与 $max$ 选手有关，**且 $max$ 选手需要赢才能争取到名额**。

观察前面定义的 $cxx$，由于一组中两位选手实力都是 $max$，所以不论两人胜负必贡献恰好 $1$ 个 $max+1$。

于是在整场比赛结束后，$a'_i = max+1$ 的 $i$ 个数一定介于 $[cxx,cntmax]$ 之间。

然后依旧是分讨，对于一个 $a_x = max$，其在该情况获胜的概率分别为：

- $x \in cxx$，也就是 $x$ 所在组的两人都是 $max$。
    - 枚举 $i$ 表示 $a'_j = max+1$ 的人数，达成该情况的概率为 $\frac{1}{2^{cntmax-cxx}} \times \binom{cntmax-cxx}{i-cxx}$，还需乘上选中 $x$ 作为最终赢家的概率 $\frac{1}{i}$，最终算式为
    - $$\sum_{i=cxx}^{cntmax} \frac{1}{i} \times \frac{1}{2^{cntmax-cxx+1}} \times \binom{cntmax-cxx}{i-cxx}$$

- $x \notin cxx$，也就是 $x$ 所在组的另一人 $< max$。
    - 枚举 $i$ 表示 $a'_j = max+1$ 的人数，由于 $a'_x = max+1$，所以 $i$ 的实际范围是 $[cxx+1,cntmax]$。达成情况的概率是 $\frac{1}{2^{cntmax-cxx}} \times \binom{cntmax-cxx-1}{i-cxx-1}$，还需乘上 $\frac{1}{i}$，最终算式为
    - $$\sum_{i=cxx+1}^{cntmax} \frac{1}{i} \times \frac{1}{2^{cntmax-cxx}} \times \binom{cntmax-cxx-1}{i-cxx-1}$$

给了一大坨式子却不讲原因有啥用啊？简单解释一下原因吧。

$\frac{1}{i}$ 是什么意思大家一定都理解，因为存在 $i$ 个 $max + 1$ 所以需要等概率选取其中一个作为最终赢家（题目要求）。

接着是 $\frac{1}{2^{cntmax-cxx}}$，这个部分与 $i$ 值**完全无关**，因为所有含 $max$ 组中要求 $max$ 获胜的概率与要求 $max$ 不获胜的概率相同，都是 $\frac{1}{2}$。但是这里为什么不是 $\frac{1}{2^{cntmax}}$ 呢？因为 $cxx$ 组 $(max,max)$ 中不论输赢都会贡献 $cxx$ 个 $max + 1$，它们不需要考虑概率，对总概率没有影响。 

最后组合数 $\binom{cntmax-cxx}{i-cxx}$ 是什么意思呀，当然就是在所剩的 $cntmax-cxx$ 个含 $max$ 的组中选出 $i - cxx$ 个作为 $max + 1$ 的方案数啦！两个数都要 $-cxx$ 的原因应该不用我多说了。至于为什么当 $x$ 所在组另一人 $< max$ 时这个组合数是 $\binom{cntmax-cxx-1}{i-cxx-1}$ 呢，嗯，因为必须要选 $x$ 所在的这一组呀，所以可选范围少一个、选择数量也少一个啦。

### $\max a'_i = max$

这个是更为复杂的一种情况。由于前面已经讲过一次原因，只要你理解了前面原因的本质，后续的原因是类似的，也能自己理解，所以就不过多展开了喵。~~其实是因为码字有点累喵。~~

在这类情况中，两类选手 $max-1$ 和 $max$ 都有获胜的希望，但 $max-1$ 希望自己赢而 $max$ 必须输。注意这里的用词，$max-1$ 是想赢（因为赢了才有机会），$max$ 是必须输（要是赢了会有 $max+1$ 是不被允许的）。

不过注意，当 $cxx > 0$ 时**不存在这类情况**，因为 $cxx$ 组一定会贡献一个 $max+1$ 导致 $\max a'_i$ 不可能是 $max$，所以这类情况要特判掉。

于是在这种情况下有一个**固定概率系数**（原谅我不会用词只能这么表达）$ps = \frac{1}{2^{cntmax}}$，因为我们需要确保每个 $max$ 都输掉。

那么最坏情况下会有多少个 $max$，最优情况下又会有多少个 $max$ 呢？简单推一下就能得到下界 $st = cntmax + cax + cll$ 和上界 $up = cntmax + clos$，这个比较显然，可以自己证一下（基本只要知道这些变量的含义就知道为什么了喵）。

然后就是真正的大力分讨了，假设当前考虑的是 $a_x$，则总共存在三种情况（必要处会简要介绍原因，否则只会给出式子，读者可自行分析由来）：

- $a_x = max$ 或 $x$ 所在组另一人为 $max$（即 $x \in cax$）：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st}} \times \binom{up-st}{i-st} \right ) \times ps$$
    - 理解由来时可以把 $a_x = max$ 和 $x \in cax$ 两种情况拆开推，由于最终得到的算式是一样的所以才整合为一类了。

- $x \in cll$，即 $x$ 所在组为 $(max-1,max-1)$：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st+1}} \times \binom{up-st}{i-st} \right ) \times ps$$
    - 相较于第一类只多乘了一个 $\frac{1}{2}$，因为在此处虽然 $x$ 赢还是 $x$ 的对手赢对总 $max$ 个数是不影响的，但是为了让 $a'_x = max$ 必须保证 $x$ 获胜，因此多乘了 $\frac{1}{2}$。

- $\text{otherwise}$，不属于上述两类的一般情况，$x$ 所在组另一人 $< max-1$：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st}} \times \binom{up-st-1}{i-st-1} \right ) \times ps$$
    - 相较于第一类，只是组合数部分变为了 $\binom{up-st-1}{i-st-1}$（上下各减 $1$），这是因为选择的时候必须选入 $x$ 所在组，因此可选范围少一个、选择数量也少一个。

详细的原因解释在此不多展开，如果有不懂的可以评论区留言，我看到后会第一时间私信解释的喵。

### 总结思路

把所有式子放在一起就能得到最后的答案了，注意一个 $x$ 可能在两类情况中都有概率，此时要将得到的概率相加。

实现不难，但要小心细节。

组合数的处理需要预处理阶乘与阶乘的逆元，以及需要写好快速幂函数，因为随时需要算 $2$ 的多少多少次方。

::::success[式子整合]{open}
对于 $\max a'_i = max+1$：

- $x \in cxx$：
    - $$\sum_{i=cxx}^{cntmax} \frac{1}{i} \times \frac{1}{2^{cntmax-cxx}} \times \binom{cntmax-cxx}{i-cxx}$$

- $x \notin cxx$：
    - $$\sum_{i=cxx+1}^{cntmax} \frac{1}{i} \times \frac{1}{2^{cntmax-cxx}} \times \binom{cntmax-cxx-1}{i-cxx-1}$$

对于 $\max a'_i = max$（$cxx > 0$ 时此项不存在）：

- $a_x = max$ 或 $x \in cax$：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st}} \times \binom{up-st}{i-st} \right ) \times ps$$

- $x \in cll$：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st+1}} \times \binom{up-st}{i-st} \right ) \times ps$$

- $\text{otherwise}$：
    - $$\left ( \sum_{i=st}^{up} \frac{1}{i} \times \frac{1}{2^{up-st}} \times \binom{up-st-1}{i-st-1} \right ) \times ps$$

::::

### 参考实现

代码中沿用了上面用到变量名的名字，但一些临时变量的名字也可能有些不知所云，谨慎观看。

::::success[code && [submission](https://atcoder.jp/contests/abc463/submissions/76864277)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 5e5+5;
const LL MOD = 998244353;
LL n,a[N],p[N],maxa;
LL cntmax,cxx,cax,cll,clos,st,up,ps;
LL fac[N],inv[N];
LL nres,yres;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LL QP(LL x,LL y=MOD-2){
    LL as=1;
    while(y){
        if(y&1)as=as*x%MOD;
        x=x*x%MOD,y>>=1;
    }return as;
}
void init_(){
    fac[0]=1,inv[0]=1;
    for(LL i=1;i<=2*n;i++)
        fac[i]=fac[i-1]*i%MOD;
    inv[2*n]=QP(fac[2*n]);
    for(LL i=2*n-1;i>=1;i--)
        inv[i]=inv[i+1]*(i+1)%MOD;
    return;
}
int l(int u){return 2*u-1;}
int r(int u){return 2*u;}
int ner(int u){return (u&1?u+1:u-1);}
LL C(LL x,LL y){
    if(x<y)return 0;
    LL res=fac[x]*inv[x-y]%MOD;
    return res*inv[y]%MOD;
}
int main(){
    n=read(),init_();
    for(int i=1;i<=n;i++)
        a[l(i)]=read(),a[r(i)]=read(),
        maxa=max({maxa,a[l(i)],a[r(i)]});
    for(int i=1;i<=n;i++){
        int x=a[l(i)],y=a[r(i)];
        if(x>y)swap(x,y);
        if(y==maxa)cntmax++;
        if(x==maxa)cxx++;
        if(x==maxa-1&&y==maxa)cax++;
        if(x==maxa-1&&y==maxa-1)cll++;
        if(x==maxa-1||y==maxa-1)clos++;
    }
    nres=0;
    for(LL i=cxx+1;i<=cntmax;i++){
        LL tmp=i*QP(2,cntmax-cxx)%MOD;
        LL ad=QP(tmp)*C(cntmax-cxx-1,i-cxx-1)%MOD;
        nres=(nres+ad)%MOD;
    }
    yres=0;
    for(LL i=cxx;i<=cntmax;i++){
        LL tmp=i*QP(2,cntmax-cxx+1)%MOD;
        LL ad=QP(tmp)*C(cntmax-cxx,i-cxx)%MOD;
        yres=(yres+ad)%MOD;
    }
    for(LL i=1;i<=2*n;i++){
        if(a[i]!=maxa)continue;
        //当前考虑最高为 max+1 所带来的贡献
        if(a[ner(i)]==maxa)//i in cxx
            p[i]=(p[i]+yres)%MOD;
        else p[i]=(p[i]+nres)%MOD;//i not in cxx
    }
    if(cxx){
        for(int i=1;i<=2*n;i++)
            cout<<p[i]<<" ";cout<<"\n";
        return 0;
    }
    st=cntmax+cax+cll,up=cntmax+clos;
    yres=0;
    ps=QP(QP(2,cntmax));
    for(LL i=st;i<=up;i++){
        LL tmp=i*QP(2,up-st)%MOD;
        LL ad=QP(tmp)*C(up-st,i-st)%MOD;
        yres=(yres+ad)%MOD;
    }
    nres=0;
    for(LL i=st+1;i<=up;i++){
        LL tmp=i*QP(2,up-st)%MOD;
        LL ad=QP(tmp)*C(up-st-1,i-st-1)%MOD;
        nres=(nres+ad)%MOD;
    }
    for(LL i=1;i<=2*n;i++){
        if(a[i]<maxa-1)continue;
        //当前考虑最高为 max 所带来的贡献
        if(a[i]==maxa)
            p[i]=(p[i]+ps*yres%MOD)%MOD;
        else if(a[ner(i)]<maxa-1)
            p[i]=(p[i]+ps*nres%MOD)%MOD;
        else if(a[ner(i)]==maxa-1)
            p[i]=(p[i]+ps*yres%MOD*QP(2)%MOD)%MOD;
        else p[i]=(p[i]+ps*yres%MOD)%MOD;
    }
    for(int i=1;i<=2*n;i++)
        cout<<p[i]<<" ";cout<<"\n";
    return 0;
}
```
::::

### 后记

感觉是质量挺不错的题吧，挺锻炼推式子能力的，考的就是一个严谨和细心，因为有很多不同情况需要分类讨论，且各种边界情况特殊情况都要单独考虑，稍不留神可能就多算、漏算了，要做对还是不容易的。

总而言之就是，这种题是怎么被我自己切出来的（。

彩蛋：[写了两页的草稿纸。](https://cdn.luogu.com.cn/upload/image_hosting/4vkouh5m.png)我绝不会告诉你这篇题解就是对着我的草稿纸抄的哈哈，~~如果你眼神够好也可以不看题解对着我的草稿纸看~~。唉不是我怎么公开爆字迹了啊啊啊。

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：kac17（UID 745484）
- 发布时间：2026-06-22 18:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/8sx22wqa

#### 关键思路

假设在进行最后的比赛之前，所有选手中胜场最高的选手的胜场是 $maxn$ ，那么显然只有当前胜场为 $maxn$ 或者 $maxn-1$ 的选手才有可能成为最终的冠军。

先考虑最终胜场最多的选手的胜场是 $maxn$ 的情况。这种情况相对复杂一点。
+ 对于当前胜场已经为 $maxn$ 的选手，那么他这场比赛一定不能获胜。
+ 对于当前胜场为 $maxn-1$ 的选手，如果他这场比赛获胜，那么他有可能成为最后的冠军。

显然，这里面的变量就是到底有多少当前胜场为 $maxn-1$ 的选手会取胜。有一些情况比较特殊的对局的结果是已经可以确定了的。下面用 $a,b$ 来表示对局的两位选手的胜场。
+ $a=maxn,b=maxn$ ，这种情况显然是不可能出现的。
+ $a=maxn,b<naxn$ ，一定是 $b$ 选手取胜，则最终计算概率的时候基数 $base$ 变成了 $base/2$ 。
+ $a=maxn-1,b=maxn-1$ ，这种情况比较特殊，无论谁取胜都会贡献一个最终胜场为 $maxn$ 的选手。
+ 
算的时候大致就是先根据上面的这些特殊情况算出 $base,cnt$ ，分别表示概率的基数和胜场一定为 $maxn$ 的选手的个数。再用 $rest$ 记录剩下的情况中胜场可能为 $maxn$ 的选手的个数。由于最终可能成为冠军的选手是有区别的，所以需要同时计算 $tans$ 和 $rans$ 两个值，一个用来辅助计算 “当前胜场为 $maxn-1$ 的选手夺冠的概率” ，一个用来辅助计算 ”当前胜场为 $maxn$ 的选手的夺冠概率“。

再就是最终胜场最多的选手的胜场是 $maxn+1$ 的情况。与上面类似去考虑即可。

时间复杂度 $O(n\log n)$ 。

#### 代码实现
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
typedef pair<int,int> pii;
const int N=4e5+5,mod=998244353;
int n,maxn=-1,fac[N],infac[N],pw[N],inpw[N],ans[N];
bool flag[N];pii a[N];
inline int qpow(int a,int b){
    int res=1;while(b){
        if(b&1)res=res*a%mod;
        a=a*a%mod,b>>=1;
    }return res;
}
inline void premake(){
    fac[0]=1;for(int i=1;i<=N-5;i++)fac[i]=fac[i-1]*i%mod;
    infac[N-5]=qpow(fac[N-5],mod-2);for(int i=N-6;i>=0;i--)infac[i]=infac[i+1]*(i+1)%mod;
    pw[0]=1;for(int i=1;i<=N-5;i++)pw[i]=pw[i-1]*2%mod;
    inpw[N-5]=qpow(pw[N-5],mod-2);for(int i=N-6;i>=0;i--)inpw[i]=inpw[i+1]*2%mod;
}
inline int C(int p,int q){return fac[p]*infac[q]%mod*infac[p-q]%mod;}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    premake();inpw[0]=1;
    cin>>n;for(int i=1;i<=n;i++)cin>>a[i].first>>a[i].second;
    for(int i=1;i<=n;i++)maxn=max(maxn,a[i].first),maxn=max(maxn,a[i].second);
    //最终最大胜场为maxn
    memset(flag,0,sizeof flag);int base=1,cnt=0,rest=0;
    for(int i=1;i<=n;i++){
        if(a[i].first==maxn-1&&a[i].second==maxn-1)cnt++;
        else if(a[i].first==maxn&&a[i].second==maxn)base=0;
        else if(a[i].first+a[i].second==maxn*2-1)base=base*inpw[1]%mod,cnt+=2;
        else if(a[i].first==maxn||a[i].second==maxn)base=base*inpw[1]%mod,cnt+=1;
        else flag[i]=1;
    }
    for(int i=1;i<=n;i++)if(flag[i]&&(a[i].first==maxn-1||a[i].second==maxn-1))rest++;
    int tans=0,rans=qpow(cnt,mod-2)*base%mod*inpw[rest]%mod;
    // cout<<base<<' '<<cnt<<' '<<rest<<'\n';
    for(int i=1;i<=rest;i++){
        tans=(tans+qpow(cnt+i,mod-2)*base%mod*C(rest-1,i-1)%mod*inpw[rest]%mod)%mod;
        rans=(rans+qpow(cnt+i,mod-2)*base%mod*C(rest,i)%mod*inpw[rest]%mod)%mod;
    }
    for(int i=1;i<=n;i++){
        if(a[i].first==maxn-1&&a[i].second<maxn-1)ans[i*2-1]=(ans[i*2-1]+tans)%mod;
        if(a[i].first<maxn-1&&a[i].second==maxn-1)ans[i*2]=(ans[i*2]+tans)%mod;
        if(a[i].first==maxn)ans[i*2-1]=(ans[i*2+1]+rans)%mod;
        if(a[i].second==maxn)ans[i*2]=(ans[i*2]+rans)%mod;
        if(a[i].first==maxn-1&&a[i].second==maxn)ans[i*2-1]=(ans[i*2-1]+rans)%mod;
        if(a[i].first==maxn&&a[i].second==maxn-1)ans[i*2]=(ans[i*2]+rans)%mod;
        if(a[i].first==maxn-1&&a[i].second==maxn-1)ans[i*2-1]=(ans[i*2-1]+rans*inpw[1]%mod)%mod,ans[i*2]=(ans[i*2]+rans*inpw[1]%mod)%mod;
    }
    //最终最大胜场为maxn+1
    memset(flag,0,sizeof flag);cnt=0,rest=0;
    for(int i=1;i<=n;i++){
        if(a[i].first==maxn&&a[i].second==maxn)cnt++;
        else flag[i]=1;
    }
    for(int i=1;i<=n;i++)if(flag[i]&&(a[i].first==maxn||a[i].second==maxn))rest++;
    tans=0,rans=qpow(cnt,mod-2)*inpw[rest]%mod;
    for(int i=1;i<=rest;i++){
        tans=(tans+qpow(cnt+i,mod-2)*C(rest-1,i-1)%mod*inpw[rest]%mod)%mod;
        rans=(rans+qpow(cnt+i,mod-2)%mod*C(rest,i)%mod*inpw[rest]%mod)%mod;
    }
    for(int i=1;i<=n;i++){
        if(a[i].first==maxn&&a[i].second==maxn)ans[i*2-1]=(ans[i*2-1]+rans*inpw[1]%mod)%mod,ans[i*2]=(ans[i*2]+rans*inpw[1]%mod)%mod;
        else if(a[i].first==maxn)ans[i*2-1]=(ans[i*2-1]+tans)%mod;
        else if(a[i].second==maxn)ans[i*2]=(ans[i*2]+tans)%mod;
    }
    for(int i=1;i<=2*n;i++)cout<<ans[i]<<' ';
    return 0;
}

---

### 题解 3：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：dami826（UID 524091）
- 发布时间：2026-06-24 15:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ckwm8g5i

前面忘了，`=` 写成 `+=` 吃一发。

令 $B_{i,j}$（$1 \leq i \leq N,0 \leq j \leq 1$）为 $A_{2i+j-1}$。

注意到只有 $B_{i,j} \gt \max\limits_{k,p} B_{k,p}-2$ 的 $(i,j)$ 才有可能冠军，那么我们可以令所有 $B_{i,j} \leftarrow \max(B_{i,j}-\max\limits_{k,p} B_{k,p}+2,0)$，容易发现本质相同。

令 $S_{i,j}$（$0 \leq i,j \leq 2$）为 $\sum\limits_{k,p}[B_{k,p}=i][B_{k,1-p}=j]$，我们称一个 $(i,j)$ 是 $(k,p)$ 类的，当且仅当 $B_{i,j}=k,B_{i,1-j}=p$。

此时容易发现只要冠军 $(i,j)$ 对应的有序数对 $(B_{i,j},B_{i,1-j})$ 相同答案就相同，那么考虑分讨：

- 若 $B_{i,j}=0$，显然概率为 $0$。
- 若 $B_{i,j}=1$，那么所有 $2$ 都不能赢，所以要求 $S_{2,2}=0$（因为两个 $2$ 一定会有一个赢），此时答案为：
    
  $\dfrac{1}{2^{S_{2,1}+S_{2,0}+[B_{i,1-j}\neq2]}}\sum\limits_{k=0}^{S_{1,0}-[B_{i,1-j}=0]}\dfrac{1}{S_{2,0}+2S_{2,1}+\frac{S_{1,1}}{2}+i+[B_{i,1-j}=0]}\cdot\dfrac{C_{S_{1,0}-[B_{i,1-j}=0]}^k}{2^{S_{1,0}-[B_{i,1-j}=0]}}$

  其中第一部分是已经确定的自己这一场必须赢以及所有 $2$ 都不能赢的概率，由于 $2$ 都不能赢，$(1,1)$ 类谁赢本质相同，所以只有 $(1,0)$ 类赢不赢才有可能影响答案，枚举它赢了多少个，答案式子中第二个分式就是在所有的最大值中选中指定人的概率，第三个分式是 $(1,0)$ 恰好赢了 $k$ 个的概率。

- 若 $B_{i,j}=2$，考虑再次分讨 $B_{i,1-j}$ 是否为 $2$。

  - 若 $B_{i,1-j} \neq 2$，则有两种情况：

    - 若这场不赢夺冠，情况与 $1$ 赢后夺冠本质相同，式子上稍作微调即可。
    - 若这场赢后夺冠，则概率为：

      $\dfrac{1}{2}\sum\limits_{k=0}^{S_{2,0}+S_{2,1}-1}\dfrac{1}{\frac{S_{2,2}}{2}+i+1}\cdot\dfrac{C_{S_{2,0}+S_{2,1}-1}^{k}}{2^{S_{2,0}+S_{2,1}-1}}$

      其中第一部分为这场赢的概率，由于 $(1,1)$ 类和 $(2,2)$ 类谁赢本质相同，所以只有 $(2,0)$ 类和 $(2,1)$ 类赢不赢才有可能影响答案，枚举它赢了多少个，答案式子中第二个分式就是在所有的最大值中选中指定人的概率，第三个分式是 $(2,0)$ 和 $(2,1)$ 恰好赢了 $k$ 个的概率。
  - 若 $B_{i,1-j}=2$，则情况与 $(2,0)$ 和 $(2,1)$ 赢后夺冠本质相同，式子上稍做微调即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353 
using namespace std;
int power(int base,int x){
	int res=1;
	while(x){
		if(x&1){
			res=res*base%mod;
		}
		base=base*base%mod;
		x>>=1;
	}
	return res;
}
int n,s[200010][2],cnt[3][3],ans[3][3],i2pow[200010],fac[200010],inv[200010];
int c(int x,int y){
	return fac[x]*inv[y]%mod*inv[x-y]%mod;
}
signed main(){
	scanf("%lld",&n);
	fac[0]=inv[0]=i2pow[0]=1;
	int i2=power(2,mod-2);
	for(int i=1;i<=n;i++){
		fac[i]=fac[i-1]*i%mod;
		i2pow[i]=i2pow[i-1]*i2%mod;
		inv[i]=power(fac[i],mod-2);
	}
	int maxn=0;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=1;j++){
			scanf("%lld",&s[i][j]);
			maxn=max(maxn,s[i][j]);
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<=1;j++){
			s[i][j]=max(0ll,s[i][j]-(maxn-2));
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<=1;j++){
			cnt[s[i][j]][s[i][!j]]++;
		}
	}
	if(!cnt[2][2]){
		for(int i=0;i<=cnt[1][0]-1;i++){
			ans[1][0]=(ans[1][0]+power(cnt[2][0]+cnt[2][1]*2+cnt[1][1]/2+i+1,mod-2)*i2pow[cnt[1][0]-1]%mod*c(cnt[1][0]-1,i)%mod)%mod; 
		}
		ans[1][0]=ans[1][0]*i2pow[cnt[2][1]+cnt[2][0]+1]%mod;
		for(int i=0;i<=cnt[1][0];i++){
			ans[1][1]=(ans[1][1]+power(cnt[2][0]+cnt[2][1]*2+cnt[1][1]/2+i,mod-2)*i2pow[cnt[1][0]]%mod*c(cnt[1][0],i)%mod)%mod; 
		}
		ans[1][1]=ans[1][1]*i2pow[cnt[2][1]+cnt[2][0]+1]%mod;
		for(int i=0;i<=cnt[1][0];i++){
			ans[1][2]=(ans[1][2]+power(cnt[2][0]+cnt[2][1]*2+cnt[1][1]/2+i,mod-2)*i2pow[cnt[1][0]]%mod*c(cnt[1][0],i)%mod)%mod; 
		}
		ans[1][2]=ans[1][2]*i2pow[cnt[2][1]+cnt[2][0]]%mod;
		for(int i=0;i<=cnt[1][0];i++){
			ans[2][0]=(ans[2][0]+power(cnt[2][0]+cnt[2][1]*2+cnt[1][1]/2+i,mod-2)*i2pow[cnt[1][0]]%mod*c(cnt[1][0],i)%mod)%mod; 
		}
		ans[2][0]=ans[2][0]*i2pow[cnt[2][1]+cnt[2][0]]%mod;
	}
	int tmp=0;
	for(int i=0;i<=cnt[2][1]+cnt[2][0]-1;i++){
		tmp=(tmp+power(cnt[2][2]/2+i+1,mod-2)*i2pow[cnt[2][1]+cnt[2][0]-1]%mod*c(cnt[2][1]+cnt[2][0]-1,i)%mod)%mod; 
	}
	ans[2][0]=(ans[2][0]+i2*tmp%mod)%mod;
	ans[2][1]=ans[2][0]; 
	for(int i=0;i<=cnt[2][1]+cnt[2][0];i++){
		ans[2][2]=(ans[2][2]+power(cnt[2][2]/2+i,mod-2)*i2pow[cnt[2][1]+cnt[2][0]]%mod*c(cnt[2][1]+cnt[2][0],i)%mod)%mod;
	} 
	ans[2][2]=ans[2][2]*i2%mod;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=1;j++){
			printf("%lld ",ans[s[i][j]][s[i][!j]]);
		}
	}
	return 0;
} 
```

---

### 题解 4：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：__O_v_O__（UID 752549）
- 发布时间：2026-06-23 18:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/53wx7m65

我们发现，在所有比赛结束后，每个人的胜场数最多只会增加 $1$。那么假设原来 $A$ 的最大值为 $mx$，最后只有 $A_i=mx$ 或 $A_i=mx-1$ 的 $i$ 可能获得胜利。

于是我们按照 $A$ 把所有人分成三类：$=mx,=mx-1,\le mx-2$，分别标为 $2,1,0$。

继续把所有要对战的组分成 $5$ 类：$(2,2),(2,1),(2,0),(1,1),(1,0)$，设每类的出现次数为 $s_1,s_2,s_3,s_4,s_5$。注意 $(0,0)$ 一定不会对答案产生任何贡献，所以忽略。

接下来开始分讨，假设当前计算 $x$ 胜利的概率：

- 若 $x$ 在一组 $(2,2)$ 内：首先 $x$ 这一场必须赢，然后 $A_x$ 变成 $mx+1$。此时所有 $(2,2)$ 中必有一个变成 $mx+1$，所有 $(2,1)$ 和 $(2,0)$ 有 $\frac{1}{2}$ 概率出现 $mx+1$。枚举 $(2,1),(2,0)$ 中 $k$ 个变成 $mx+1$，概率 $\frac{\binom{s_2+s_3}{k}}{2^{s_2+s_3}}$，此时 $x$ 最终获胜的概率 $\frac{1}{s_1+k}$，则期望为：

$$\frac{1}{{2^{s_2+s_3}}}\sum\limits_{k=0}^{s_2+s_3}\binom{s_2+s_3}{k} \frac{1}{s_1+k}$$

- 若 $x$ 在 $(2,1)$ 或 $(2,0)$ 内：这时 $x$ 不一定要赢了，又有两种情况：

  - 如果存在 $(2,2)$ 对，那么 $x$ 必须赢，因为最后一定会存在 $mx+1$。此时确定会产生 $s_1+1$ 个 $mx+1$，有 $s_2+s_3-1$ 对有 $\frac{1}{2}$ 概率产生 $mx+1$。我们发现这时和第一种情况很类似，只需要把式子中的 $s_1$ 变成 $s_1+1$，$s_2+s_3$ 变成 $s_2+s_3-1$。
 
  - 否则 $x$ 可以输，此时必须 $s_1=0$。如果 $x$ 决定赢，那么确定 $1$ 个 $mx+1$，$s_2+s_3-1$ 对 $\frac{1}{2}$ 概率 $mx+1$；如果 $x$ 决定输，此时所有其他 $(2,1)$ 和 $(2,0)$ 中的 $2$ 也必须输，然后剩下就是确定 $2s_2+s_3+s_4$ 个产生 $mx$，$s_5$ 对有 $\frac{1}{2}$ 概率（$2s_2$ 是因为 $(2,1)$ 中的 $2$ 必须输，使得 $1$ 变成了 $mx$，每一对产生 $2$ 的贡献）。
 
- $x$ 在 $(1,1)$ 或 $(1,0)$ 内，基本思路类似，细节就不写了，太复杂了>_<

我们发现上面过程中，出现了很多这类问题：确定会产生 $n$ 个最大值，剩下有 $m$ 对数有 $\frac{1}{2}$ 的概率产生最大值，我们把答案记录为 $f_{n,m}$。这个可以 $O(m)$ 算出，具体式子和第一种情况里面的式子类似。

但是如果要算多次 $f_{n,m}$ 复杂度就会爆炸。发现我们能用到的 $f_{n,m}$ 只有很少几个（如第一种情况只会用 $f_{s_1,s_2+s_3}$），预处理出来即可。

分讨非常复杂，很容易写错，写着写着就晕了，赛时写了 1h。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int p=998244353,N=5e5+5;
int n,a[N],tp[N],op[N],mx=-1,an[N*2];
int fa[N],in[N],p2[N],iv[N*2],i2;
int k,ms,mo,ss,so,cn;
int pw(int x,int y){
	int re=1;
	while(y){
		if(y&1)re=re*x%p;
		x=x*x%p,y>>=1;
	}
	return re;
}
int C(int x,int y){
	return fa[x]*in[y]%p*in[x-y]%p;
}
int ca(int x,int k){//f(x,k)
	if(!k)return iv[x];int re=0;
	for(int i=0;i<=k;i++)
		re=(re+C(k,i)*iv[x+i])%p;
	return re*p2[k]%p;
}
signed main(){
	ios::sync_with_stdio(0),cin>>n;
	fa[0]=p2[0]=iv[1]=1,i2=(p+1)/2;
	for(int i=1;i<N;i++)fa[i]=fa[i-1]*i%p;
	in[N-1]=pw(fa[N-1],p-2);
	for(int i=N-2;i>=0;i--)in[i]=in[i+1]*(i+1)%p;
	for(int i=1;i<N;i++)p2[i]=p2[i-1]*i2%p;
	for(int i=2;i<=6e5;i++)iv[i]=(p-p/i)*iv[p%i]%p;//上面都是预处理
	for(int i=1;i<=2*n;i++)
		cin>>a[i],mx=max(mx,a[i]);
	for(int i=1;i<=n*2;i++){
		if(a[i]==mx)tp[i]=2;
		else if(a[i]==mx-1)tp[i]=1;
		else tp[i]=0;
	}
	for(int i=1;i<=n;i++){
		int u=i*2-1,v=i*2,a1=tp[u],a2=tp[v];
		op[u]=a2,op[v]=a1;
		if(a1==2&&a2==2)k++;
		else if(a1==2&&a2==1||a1==1&&a2==2)ms++;
		else if(a1==2&&a2==0||a1==0&&a2==2)mo++;
		else if(a1==1&&a2==1)ss++;
		else if(a1==1&&a2==0||a1==0&&a2==1)so++;
	}
	cn=ms+mo;
	int s1=ca(k,cn);//k,cn
	int s2=(cn?ca(k+1,cn-1):0);//k+1,cn-1
	int s3=(cn?ca(1,cn-1):0);//1,cn-1
	int s4=ca(cn+ms+ss,so);//cn+ms+ss,so
	int s5=(so?ca(cn+ms+ss+1,so-1):0);//cn+ms+ss+1,so-1
	int w=p2[cn];//1/(2^cn)
	for(int i=1;i<=n*2;i++){
		if(tp[i]==0)an[i]=0;
		else if(tp[i]==2){
			if(op[i]==2)an[i]=i2*s1%p;
			else{
				if(k>0)an[i]=i2*s2%p;
				else an[i]=(i2*s3+w*s4)%p;
			}
		}else{
			if(k>0)an[i]=0;
			else{
				if(op[i]==1)an[i]=w*i2%p*s4%p;
				else if(op[i]==2)an[i]=w*s4%p;
				else an[i]=w*i2%p*s5%p;
			}
		}
	}
	for(int i=1;i<=n*2;i++)cout<<an[i]<<' ';
	return 0;
}
```

---

### 题解 5：ABC463F 超级大分讨

- 作者：hlw7902（UID 970712）
- 发布时间：2026-06-24 16:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/st4os20q

[题目](https://atcoder.jp/contests/abc463/tasks/abc463_f)[传送门](https://www.luogu.com.cn/problem/AT_abc463_f)

特别恶心的 F。
### 题意
有 $2N$ 个选手参与比赛，每个人一开始有各自的获胜次数 $A_i$。接下来有 $N$ 场比赛，每场比赛的对战双方为 $2i$ 和 $2i-1$ 号选手 $(1\le i \le N)$，两个人各有 $\frac{1}{2}$ 的概率赢（获胜次数加 $1$），另一个人输（获胜次数不变）。比赛之间互不影响。

比赛结束后，获胜次数最多的人可能当选冠军。假如有 $k$ 个人获胜次数最多，则这 $k$ 个人中每个人当选冠军的概率分别为 $\frac{1}{k}$。

求比赛结束后每个人当选冠军的概率，模 $998244353$。

### 分析
设 $m= \max^{N}_{i=1} A_i$，则最终冠军的获胜次数只可能为 $m$ 或 $m+1$。因此， $A_i<m-1$ 等效于 $A_i=0$（其不会影响答案）。

为叙述方便，在此默认 $A_{2i-1}\ge A_{2i}(1\le i\le N)$。

对于每个 $i \in [1,n]$，有有序数对 $(A_{2i},A_{2i-1})$。分别统计 $(m,m)$，$(m,m-1)$，$(m,0)$，$(m-1,m-1)$，$(m-1,0)$ 的出现次数。  

因此，需要分成冠军获胜次数为 $m$（此时应满足 $(m,m)$ 不出现）或 $m+1$ 两种大情况进行讨论。

计算每种情况的概率时，可以枚举对应情况下冠军的可能人数 $k$，分别计算后再求和。注意某些情况可能要钦定一人获胜，$k$ 的范围可能略微不同。

由于讨论的情况数远小于 $N$，总体复杂度为 $\Omicron(N\log N)$，可以通过，且效率较高。

附上 AC Code。实现细节见注释。

### AC Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=4e5+10,mod=998244353;
int n,a[N],jc[N],rjc[N],po2[N],rpo2[N],mx,cnt[7],ans[N],pb[7],tt[N],tp[N];
int quiq(int x,int p){
	int res=1;
	while(p){
		if(p&1)res=res*x%mod;
		x=x*x%mod;
		p>>=1;
	}return res;
}void ini(){
	po2[0]=1;for(int i=1;i<=4e5+2;i++)po2[i]=po2[i-1]*2%mod;
	rpo2[400002]=quiq(po2[400002],mod-2);
	for(int i=4e5+1;i>=0;i--)rpo2[i]=rpo2[i+1]*2%mod;
	jc[0]=1;for(int i=1;i<=4e5+2;i++)jc[i]=jc[i-1]*i%mod;
	rjc[400002]=quiq(jc[400002],mod-2);
	for(int i=4e5+1;i>=0;i--)rjc[i]=rjc[i+1]*(i+1)%mod;
}int C(int u,int d){
	if(u<d)return 0;
	return jc[u]*rjc[d]%mod*rjc[u-d]%mod;
}
signed main(){
	ini();
	cin>>n;
	for(int i=1;i<=2*n;i++)cin>>tt[i],mx=max(mx,tt[i]);
	for(int i=1;i<=2*n;i+=2){//统计各类数对出现次数 
		a[i]=tt[i],a[i+1]=tt[i+1];
		if(a[i]<a[i+1])swap(a[i],a[i+1]);
		if(a[i]==mx&&a[i+1]==mx)cnt[0]++,tp[i]=0;
		else if(a[i]==mx&&a[i+1]==mx-1)cnt[1]++,tp[i]=1;
		else if(a[i]==mx&&a[i+1]<mx-1)cnt[2]++,tp[i]=2;
		else if(a[i]==mx-1&&a[i+1]==mx-1)cnt[3]++,tp[i]=3;
		else if(a[i]==mx-1&&a[i+1]<mx-1)cnt[4]++,tp[i]=4;
		else tp[i]=-1;
	}
	if(!cnt[0]){
		//冠军获胜次数为m 
		int prob=0;
		for(int ex=0;ex<=cnt[4];ex++){
			//cnt[4]的部分不确定，因此枚举 
			prob=(prob+C(cnt[4],ex)*rpo2[cnt[1]+cnt[2]+cnt[4]]%mod
			*quiq(2*cnt[1]+cnt[2]+cnt[3]+ex,mod-2)%mod)%mod;
		}
		if(cnt[1])pb[1]=prob;
		if(cnt[2])pb[2]=prob;
		if(cnt[3])pb[3]=prob*rpo2[1]%mod;//(m-1,m-1)中，两个人都有1/2概率胜出，因此除以2 
		if(cnt[4]){
			//注意，计算(m-1,0)的情况时，应先钦定这个(m-1)必胜，因此ex上界为cnt[4]-1 
			for(int ex=0;ex<cnt[4];ex++){
				pb[4]=(pb[4]+C(cnt[4]-1,ex)*rpo2[cnt[1]+cnt[2]+cnt[4]]%mod
				*quiq(2*cnt[1]+cnt[2]+cnt[3]+ex+1,mod-2)%mod)%mod;
			}
		}
	}
	//冠军获胜次数为m+1 
	for(int ex=0;ex<=cnt[1]+cnt[2];ex++){
		pb[0]=(pb[0]+C(cnt[1]+cnt[2],ex)*rpo2[cnt[1]+cnt[2]+1]%mod
		*quiq(cnt[0]+ex,mod-2)%mod)%mod;
	}
	for(int ex=0;ex<cnt[1]+cnt[2];ex++){
		//此处同理，应钦定一个必胜 
		pb[5]=(pb[5]+C(cnt[1]+cnt[2]-1,ex)*rpo2[cnt[1]+cnt[2]]%mod
		*quiq(cnt[0]+ex+1,mod-2)%mod)%mod;
	}
	for(int i=1;i<=n*2;i+=2){
		int ra,rb;
		if(tp[i]==-1)ra=rb=0;
		else if(tp[i]==0)ra=rb=pb[0];
		else if(tp[i]==1)ra=(pb[1]+pb[5])%mod,rb=pb[1];
		else if(tp[i]==2)ra=(pb[2]+pb[5])%mod,rb=0;
		else if(tp[i]==3)ra=rb=pb[3];
		else ra=pb[4],rb=0;
		if(a[i]!=tt[i])swap(ra,rb);
		cout<<ra<<' '<<rb<<' ';
	}
	return 0;
}
```

---

### 题解 6：题解：ABC463F

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2026-06-21 11:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mwgshfp7

# 思路
考虑先求出出现的次数最后再除以 $2^n$。  
记 $a_i$ 的最大值为 $m$，对于每一组而言，记 $p = \max(a_{2i-1},a_{2i}),q = \min(a_{2i-1},a_{2i})$。  
那么我们有以下六种情况。  
1.  $p=m,q=m$
2.  $p=m,q=m-1$
3.  $p=m,q\le m-2$
4.  $p=m-1,q=m-1$
5.  $p=m-1,q\le m-2$
6.  $p\le m-2,q\le m-2$

记 $cnt_i$ 为第 $i - 1$ 种情况的对数，$v_{i,0/1}$ 表示第 $i - 1$ 种情况中 $p/q$ 成为最大值的次数。  
### 若 $cnt_1>0$
枚举最大值为 $m+1$ 时 $cnt_1+cnt_2$ 中有 $i$ 个为最大值的情况。
$$v_{0,0}=v_{0,1}=\sum_{i=0}^{cnt_1+cnt_2}2^{cnt_0-1+cnt_3+cnt_4+cnt_5}\times C_{cnt_1+cnt_2}^i \div (cnt_0+i)$$
枚举最大值为 $m+1$ 时除自身以外剩余 $cnt_1+cnt_2-1$ 中有 $i$ 个为最大值的情况。
$$v_{1,0}=v_{2,0}=\sum_{i=0}^{cnt_1+cnt_2 - 1}2^{cnt_0+cnt_3+cnt_4+cnt_5}\times C_{cnt_1+cnt_2-1}^i\div (cnt_0+i+1)$$
其余为 $0$。  
### 若 $cnt_1=0$ 
枚举最大值为 $m$ 时 $cnt_4$ 中有 $i$ 个为最大值的情况（即 $v_{1,1}$），加上枚举最大值为 $m+1$ 时除自身以外剩余 $cnt_1+cnt_2 - 1$ 中有 $i$ 个为最大值的情况。
$$v_{1,0}=v_{2,0}=v_{1,1}+\sum_{i=0}^{cnt_1+cnt_2}2^{cnt_0+cnt_3+cnt_4+cnt_5}\times C_{cnt_1+cnt_2-1}^i\div (cnt_0+i+1)$$
枚举最大值为 $m$ 时 $cnt_4$ 中有 $i$ 个为最大值的情况。  
$$v_{1,1}=\sum_{i=0}^{cnt_4}2^{cnt_3+cnt_5}\times C_{cnt_4}^i\div (2cnt_1+cnt_2+cnt_3+i)$$
$$v_{3,0}=v_{3,1}=v_{1,1}\div 2$$
枚举最大值为 $m$ 时除自身以外剩余 $cnt_4-1$ 中有 $i$ 个为最大值的情况。
$$v_{4,0}=\sum_{i=0}^{cnt_4-1}2^{cnt_3+cnt_5}\times C_{cnt_4-1}^i\div (2cnt_1+cnt_2+cnt_3+i+1)$$
其余为 $0$。  
预处理阶乘和逆元可以做到时间复杂度 $O(n)$。
# 代码
```
#include<iostream>
using namespace std;
#define ll long long
#define int long long
int read() {
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N = 1e6 + 10;
const int mod = 998244353;
int n;
int a[2 * N];
int cnt[6];
int v[6][2];
int m;
int t[N];
int quick_pow(ll base,int eps) {
    ll ans = 1;
    for (; eps; eps >>= 1) {
        if (eps & 1) ans = ans * base % mod;
        base = base * base % mod;
    }
    return ans;
}
int fac[N],ifac[N];
int inv[N];
int ipow[N];
int pw[N];
void init(int n) {
    fac[0] = 1;
    for (int i = 1; i <= n; i++) fac[i] = (ll)fac[i - 1] * i % mod;
    ifac[n]  = quick_pow(fac[n],mod - 2);
    for (int i = n; i >= 1; i--) ifac[i - 1] = (ll)ifac[i] * i % mod;
    inv[1] = 1;
    for (int i = 2; i <= n; i++) {
        inv[i] = (ll)(mod - mod / i) * inv[mod % i] % mod;
    }
    ipow[0] = 1;
    ipow[1] = inv[2];
    pw[0] = 1;
    pw[1] = 2;
    for (int i = 2; i <= n; i++) {
        ipow[i] = ipow[i - 1] * inv[2] % mod;
        pw[i] = pw[i - 1] * 2 % mod;
    }
}
int C(int n,int m) {
    if (n < 0 || m < 0 || n < m) return 0;
    return (ll)fac[n] * ifac[m] % mod * ifac[n - m] % mod;
}
void calc() {
    if (cnt[0]) {
        for (int i = 0; i <= cnt[1] + cnt[2]; i++) {
            v[0][0] = (v[0][0] + pw[cnt[0] - 1 + cnt[3] + cnt[4] + cnt[5]] * C(cnt[1] + cnt[2],i) % mod * inv[cnt[0] + i]) % mod;
        }
        v[0][1] = v[0][0];
        for (int i = 0; i <= cnt[1] + cnt[2] - 1; i++) {
            v[1][0] = (v[1][0] + pw[cnt[0] + cnt[3] + cnt[4] + cnt[5]] * C(cnt[1] + cnt[2] - 1,i) % mod * inv[cnt[0] + i + 1]) % mod;
        }
        return;
    }
    for (int i = 0; i <= cnt[1] + cnt[2] - 1; i++) {
        v[1][0] = (v[1][0] + pw[cnt[0] + cnt[3] + cnt[4] + cnt[5]] * C(cnt[1] + cnt[2] - 1,i) % mod * inv[cnt[0] + i + 1]) % mod;
    }
    v[2][0] = v[1][0];
    for (int i = 0; i <= cnt[4]; i++) {
        v[1][1] = (v[1][1] + pw[cnt[3] + cnt[5]] * C(cnt[4],i) % mod * inv[2 * cnt[1] + cnt[2] + cnt[3] + i]) % mod;
    }
    v[3][0] = v[3][1] = v[1][1] * inv[2] % mod;
    for (int i = 0; i < cnt[4]; i++) {
        v[4][0] = (v[4][0] + pw[cnt[3] + cnt[5]] * C(cnt[4] - 1,i) % mod * inv[2 * cnt[1] + cnt[2] + cnt[3] + i + 1]) % mod;
    }
    v[1][0] = (v[1][0] + v[1][1]) % mod;
    v[2][0] = v[1][0];
}
int ans[2 * N];
signed main() {
    n = read();
    init(4 * n);
    for (int i = 1; i <= n; i++) {
        a[2 * i - 1] = read();
        a[2 * i] = read();
        m = max(m,a[2 * i - 1]);
        m = max(m,a[2 * i]);
    }
    for (int i = 1; i <= n; i++) {
        int p = 2 * i - 1,q = 2 * i;
        if (a[p] < a[q]) swap(p,q);
        if (a[p] == m) {
            if (a[q] == m) t[i] = 0;
            else if (a[q] == m - 1) t[i] = 1;
            else t[i] = 2;
        }
        else if (a[p] == m - 1) {
            if (a[q] == m - 1) t[i] = 3;
            else t[i] = 4;
        }
        else {
            t[i] = 5;
        }
        cnt[t[i]]++;
    }
    calc();
    for (int i = 1; i <= n; i++) {
        int p = 2 * i - 1,q = 2 * i;
        if (a[p] < a[q]) swap(p,q);
        ans[p] = v[t[i]][0];
        ans[q] = v[t[i]][1];
    }
    for (int i = 1; i <= 2 * n; i++) {
        ans[i] = ans[i] * ipow[n] % mod;
        // if (ans[i] < 0) ans[i] += mod;
        cout << ans[i] << " \n"[i == 2 * n];
    }
    return 0;
}
```

---

### 题解 7：ABC463F

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-06-20 23:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ujw6g6zm

一道很史的题。

设这 $2N$ 个人的分数最大值为 $A_{\max}$。称**当前**得分为 $A_{\max}$ 的人为 **P 话哥**，当前得分为 $A_{\max}-1$ 的人为 **Q 话哥**。

我们第 $2i-1$ 个人和第 $2i$ 个人为一个组，由题目描述，一个组内只有一个人加分。

显然最终的分数最大值一定为 $A_{\max}$ 或 $A_{\max}+1$。分类讨论。

+ 最终得分最大值为 $A_{\max}+1$：

   显然一定是 P 话哥获胜。
   
   以下设：

   + **2P 组**：两个人都是 P 话哥的组。
   + **1P 组**：一个人是 P 话哥，另一个不是 P 话哥的组。
   + 有 $a$ 个 2P 组，$b$ 个 1P 组。

   显然 2P 组内一定会产生 $a$ 个最终得分为 $A_{\max}+1$ 的人。

   有以下情况：
   
   + 随便选一个 1P 组内的 P 话哥（记为 X），他在这一组内分数 $+1$ 的概率为 $\frac{1}{2}$，有 $a$ 个 2P 组内最终得分为 $A_{\max}+1$ 的人，设 1P 组内还有 $i$ 个 P 话哥分数 $+1$，则该情况出现的概率为 $\dfrac{\binom{b-1}{i}}{2^{b-1}}$，得分为 $A_{\max}+1$ 的人有 $a+i+1$ 个，则此时 X 获胜的概率为 $\dfrac{1}{a+i+1}$。枚举 $0 \sim b-1$ 的每个 $i$。X 获胜的概率为

     $$\dfrac{1}{2^b}\sum_{i=0}^{b-1}\dfrac{\binom{b-1}{i}}{a+i+1}$$

   + 随便选一个 2P 组内的 P 话哥（记为 Y），他在这一组内分数 $+1$ 的概率为 $\frac{1}{2}$，有 $a$ 个 2P 组内最终得分为 $A_{\max}+1$ 的人，设 1P 组内有 $i$ 个 P 话哥分数 $+1$，则该情况出现的概率为 $\dfrac{\binom{b}{i}}{2^{b}}$，得分为 $A_{\max}+1$ 的人有 $a+i$ 个，则此时 Y 获胜的概率为 $\dfrac{1}{a+i}$。枚举 $0 \sim b$ 的每个 $i$。Y 获胜的概率为
  
   $$\dfrac{1}{2^{b+1}}\sum_{i=0}^{b}\dfrac{\binom{b}{i}}{a+i}$$

+ 最终得分最大值为 $A_{\max}$：

  显然若不存在 2P 组才能有此情况（不然一定会出现得分为 $A_{\max}+1$ 的人），即 $a=0$。

   以下设：

   + **PQ 组**：一个人为 P 话哥，另一个为 Q 话哥的组。
   + **2Q 组**：两个人都是 Q 话哥的组。
   + **1Q 组**：一个人是 Q 话哥，另一个人啥也不是（即得分小于 $A_{\max}-2$ 的人）的组。
   + 重定义 **1P 组**：一个人是 P 话哥，另一个啥也不是的组。
   + 有 $c$ 个 P 话哥，$d$ 个 PQ 组，$e$ 个 2Q 组，$f$ 个 1Q 组，$g=c+d+e$。

   显然为了使分数最大值 $=A_{\max}$，**PQ 组内必须是 Q 话哥分数 $+1$**。产生了 $d$ 个最终得分为 $A_{\max}$ 的人。在 2Q 组内一定会产生 $e$ 个最终得分为 $A_{\max}$ 的人。此时 PQ 组加上别的不是 PQ/2Q/1Q 组的 P 话哥，共产生了 $g=c+d+e$ 个最终得分为 $A_{\max}$ 的人。但是在下面的讨论中，概率会乘上 $\dfrac{1}{2^d}$。

  

  有以下情况：

  + 随便选一个 1P/1Q 组内的 P/Q 话哥（记为 X），他在这一组内分数 $+1$（1Q 组）或不加（1P 组）的概率为 $\frac{1}{2}$，设还有 $i$ 个 1Q 组内的 Q 话哥分数 $+1$，则该情况出现的概率为 $\dfrac{\binom{f-1}{i}}{2^{f-1}}$。得分为 $A_{\max}$ 的人有 $g+i+1$ 个，则此时 X 获胜的概率为 $\dfrac{1}{g+i+1}$。枚举 $0 \sim f-1$ 的每个 $i$。X 获胜的概率为
 
    $$\dfrac{1}{2^{b+d}}\sum_{i=0}^{f-1}\dfrac{\binom{f-1}{i}}{g+i+1}$$
 
    （注意上文说了概率乘上 $\dfrac{1}{2^d}$）

  + 随便选一个 PQ 组内的人（记为 Y），设有 $i$ 个 1Q 组内的 Q 话哥分数 $+1$，则该情况出现的概率为 $\dfrac{\binom{f}{i}}{2^{f}}$。得分为 $A_{\max}$ 的人有 $g+i$ 个，则此时 X 获胜的概率为 $\dfrac{1}{g+i}$。枚举 $0 \sim f$ 的每个 $i$。X 获胜的概率为
 
    $$\dfrac{1}{2^{b+d}}\sum_{i=0}^{f}\dfrac{\binom{f}{i}}{g+i}$$
 
    （注意：Y 的加分问题已经在上文加粗部分讨论了）
 
  + 随便选一个 2Q 组内的人（记为 Z）。与上面基本一致，但是这里需要考虑 Z 在本组内只有 $\dfrac{1}{2}$ 的概率加分。答案为
 
    $$\dfrac{1}{2^{b+d\color{red}{+1}}}\sum_{i=0}^{f}\dfrac{\binom{f}{i}}{g+i}$$
 
于是，我们终于做完了这道题。还有一些细节，看代码吧。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2000100,p=998244353;
int n,c1,c2,c3,c4,c5,c6,l[N],a[N],jc[N],inv[N],jcinv[N],pinv[N],ans[N],mx;
void init(){
	inv[0]=inv[1]=1; for(int i=2;i<N;i++) inv[i]=inv[p%i]*(p-p/i)%p;
	jc[0]=1; for(int i=1;i<N;i++) jc[i]=jc[i-1]*i%p;
	jcinv[0]=1; for(int i=1;i<N;i++) jcinv[i]=inv[i]*jcinv[i-1]%p;
	pinv[0]=1,pinv[1]=499122177; for(int i=2;i<N;i++) pinv[i]=pinv[i-1]*499122177%p;
}
int C(int x,int y){return x<y||y<0?0:jc[x]*jcinv[y]%p*jcinv[x-y]%p;}
signed main(){
	cin>>n;
	for(int i=1;i<=2*n;i++) cin>>a[i],mx=max(mx,a[i]);
	init();
	for(int i=1;i<=2*n;i+=2){
		if(a[i]==mx&&a[i+1]==mx) ++c1,l[i]=1;
		else if(a[i]==mx&&a[i+1]==mx-1) ++c2,++c4,l[i]=2;
		else if(a[i]==mx-1&&a[i+1]==mx) ++c2,++c4,l[i]=3;
		else if(a[i]==mx-1&&a[i+1]==mx-1) ++c3,l[i]=4;
		else if(a[i]==mx) ++c4,l[i]=5;
		else if(a[i+1]==mx) ++c4,l[i]=6;
		else if(a[i]==mx-1) ++c5,l[i]=7;
		else if(a[i+1]==mx-1) ++c5,l[i]=8;
	}
	for(int i=1;i<=2*n;i++) c6+=(a[i]==mx);
	int p1=0; for(int i=0;i<=c4;i++) p1=(p1+C(c4,i)*inv[c1+i]%p)%p; p1=p1*pinv[c4+1]%p;
	int p2=0; for(int i=0;i<c4;i++) p2=(p2+C(c4-1,i)*inv[c1+i+1]%p)%p; p2=p2*pinv[c4]%p;
	for(int i=1;i<=2*n;i+=2){
		if(l[i]==1) ans[i]=(ans[i]+p1)%p,ans[i+1]=(ans[i+1]+p1)%p;
		if(l[i]==2||l[i]==5) ans[i]=(ans[i]+p2)%p;
		if(l[i]==3||l[i]==6) ans[i+1]=(ans[i+1]+p2)%p;
	}
	if(c1==0){
		int p3=0,c7=c6+c2+c3; for(int i=0;i<=c5;i++) p3=(p3+C(c5,i)*inv[c7+i]%p)%p; p3=p3*pinv[c5+c6]%p;
		int p4=0; for(int i=0;i<c5;i++) p4=(p4+C(c5-1,i)*inv[c7+i+1]%p)%p; p4=p4*pinv[c5+c6]%p;
		for(int i=1;i<=2*n;i+=2){
			if(l[i]==2||l[i]==3) ans[i]=(ans[i]+p3)%p,ans[i+1]=(ans[i+1]+p3)%p;
			if(l[i]==4) ans[i]=(ans[i]+p3*pinv[1]%p)%p,ans[i+1]=(ans[i+1]+p3*pinv[1])%p;
			if(l[i]==5) ans[i]=(ans[i]+p3)%p;
			if(l[i]==6) ans[i+1]=(ans[i+1]+p3)%p;
			if(l[i]==7) ans[i]=(ans[i]+p4)%p;
			if(l[i]==8) ans[i+1]=(ans[i+1]+p4)%p;
		}
	}
	for(int i=1;i<=2*n;i++) cout<<ans[i]<<' ';
	return 0;
}
```

---

### 题解 8：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：_cout_（UID 1585174）
- 发布时间：2026-06-22 10:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/aojztzkg

审核题解，管理员辛苦了！

考虑题目中说明，每个队员只能打一场比赛，也就是说，最多再赢一次，我们设 $mx$ 为选手之前赢的最多场，那么最终的冠军的获胜场数一定是 $mx+1$ 或 $mx$。

不难将选手分为三种，分别为之前获胜场数为 $mx$，$mx-1$，$0$（之前赢得少，和没赢一样，都没法取胜）。

我们将不同种类选手比赛情况列出。

我们将比赛分为两种。

一种是有 $\frac{1}{2}$ 的概率贡献一个预备冠军，$\frac{1}{2}$ 的概率什么也不贡献。

另一种是有 $p$ 的概率贡献 $k$ 个预备冠军，且 $1-p$ 的概率不合法，比如规定冠军赢的场数为 $mx$，但比赛中出现了赢 $mx+1$ 场的人。

先分类讨论最终答案为 $mx+1$ 的情况。
|    |$l$   |$r$   |$op$ |$p$  |$k$  |
|:--:|:--:|:--:|:-:|:-:|:-:|
|$num0$|$mx$  |$mx$  |$2$  |$1$  |$1$  |
|$num1$|$mx$  |$mx-1$|$1$  |无  |无  |
|$num2$|$mx$  |$0$   |$1$  |无  |无  |
|$num3$|$mx-1$|$mx-1$|$2$  |$1$  |$0$  |
|$num4$|$mx-1$|$0$   |$2$  |$1$  |$0$  |
|$num5$|$0$   |$0$   |$2$  |$1$  |$0$  |

然后是最终冠军赢了 $mx$ 场的情况。

|    |$l$   |$r$   |$op$ |$p$         |$k$  |
|:--:|:--:|:--:|:-:|:--------:|:-:|
|$num0$|$mx$  |$mx$  |$2$  |$0$         |无意义|
|$num1$|$mx$  |$mx-1$|$2$  |$\frac{1}{2}$|$2$  |
|$num2$|$mx$  |$0$   |$2$  |$\frac{1}{2}$|1  |
|$num3$|$mx-1$|$mx-1$|$2$  |$1$         |$1$  |
|$num4$|$mx-1$|$0$   |$1$  |无         |无  |
|$num5$|$0$   |$0 $  |$2$  |$1$         |$0$  |

还是比较好推的，但注意可能出现不合法情况都是 $2$，即使概率为 $\frac{1}{2}$，也不行。

:::info[最大值为 $mx+1$]
设 $P$ 为所有 $p$ 连乘，$K$ 为所有 $k$ 之和，且有 $x$ 个第一种比赛。 

我们枚举在第一种比赛中选拔上来 $i$ 个预备冠军。

那么参加第一种比赛的人答案为 $\sum_{i = 0}^{x} P \times\frac{\binom{x-1}{i-1}}{2^x\times (K+i)}$。

就是说，我们需要控制第一种比赛的胜负，且不能使第二种比赛不合法，我们从不同的第一种比赛中选取预选冠军也会影响方案数，最后由于冠军会在预选冠军中随机选取，所以还得除以 $K+i$。

参加第二种比赛的人答案为 $q_j\times\sum_{i = 0}^{x} P \times\frac{\binom{x}{i}}{2^x\times (K+i)}$，$q_j$ 表示当前的点在比赛中获胜的概率，例如 $mx$ 与 $mx$ 比赛，第一个人获胜的概率为 $\frac {1}{2}$，式子也差不多，自己理解吧。

但要注意，一些 $q_j$ 其实已经乘到 $p$ 里了，需要自己推一下哪些需要乘。 

但怎么求呢，用表格算一下 $P=1$，$K=num0$，$x=num1+num2$，枚举算即可。
:::

:::info[最大值为 $mx$]
这里的式子跟上面的式子一样，就不写了。
但 $P$，$K$，$x$ 值会改变，这里 $P=0^{num0}\times \frac{1}{2}^{num1+num2}$，$K=2\times num1+num2+num3$，$x=num4$

稍微复杂一点，但看着表格推还是好推的。
:::

建议自己手推一下，不要抄我的式子！

处理的时候肯定不能二维循环，先预处理式子中不含 $j$ 的部分，最后算答案的时候单独乘一下就行。
```cpp
#include <bits/stdc++.h>
#define N 400005
#define int long long
using namespace std;
const int mod=998244353;
int qpow(int x,int y)
{
	int res=1;
	while(y)
	{
		if(y&1)
			res=res*x%mod;
		y>>=1;
		x=x*x%mod;
	}
	return res;
}
int fac[N],sq[N],a[N],mp[N],ans[N];
int C(int n,int m)
{
	if(n<m)
		return 0;
	return fac[n]*sq[m]%mod*sq[n-m]%mod;
}
signed main()
{
	fac[0]=sq[0]=1;
	for(int i=1;i<N;i++)
		fac[i]=fac[i-1]*i%mod,sq[i]=qpow(fac[i],mod-2);
	int esp=sq[2];
	int n,mx=0;
	cin>>n;
	for(int i=1;i<=2*n;i++)
		cin>>a[i],mx=max(mx,a[i]);
	mp[mx]=2,mp[mx-1]=1;
	int num0=0,num1=0,num2=0,num3=0,num4=0,num5=0;
	for(int i=1;i<=n;i++)
	{
		int l=i*2-1,r=i*2;
		int x=mp[a[l]],y=mp[a[r]];
		if(x<y)
			swap(x,y);
		if(x==2 && y==2)
			num0++;
		if(x==2 && y==1)
			num1++;
		if(x==2 && y==0)
			num2++;
		if(x==1 && y==1)
			num3++;
		if(x==1 && y==0)
			num4++;
		if(x==0 && y==0)
			num5++;
	} 
	int x=num1+num2,k=num0,p=1,res1=0,res2=0,res3=0,res4=0;
	for(int i=0;i<=x;i++)
	{
		res1+=C(x-1,i-1)*qpow(qpow(2,x),mod-2)%mod*qpow(k+i,mod-2)%mod;
		res1%=mod;
	}
	for(int i=0;i<=x;i++)
	{
		res2+=C(x,i)*qpow(qpow(2,x),mod-2)%mod*qpow(k+i,mod-2)%mod;
		res2%=mod;
	}
	p=qpow(0,num0)*qpow(esp,num1+num2)%mod;
	x=num4;
	k=2*num1+num2+num3;
	for(int i=0;i<=x;i++)
	{
		res3+=p*C(x-1,i-1)%mod*qpow(qpow(2,x),mod-2)%mod*qpow(k+i,mod-2)%mod;
		res3%=mod;
	}
	for(int i=0;i<=x;i++)
	{
		res4+=p*C(x,i)%mod*qpow(qpow(2,x),mod-2)%mod*qpow(k+i,mod-2)%mod;
		res4%=mod;
	}
	for(int i=1;i<=n;i++)
	{
		int l=i*2-1,r=i*2,op=0;
		int x=mp[a[l]],y=mp[a[r]];
		if(x<y)
			swap(x,y),op=1;
		if(x==2 && y==2)
			ans[l]=esp*res2%mod,ans[r]=esp*res2%mod;
		if(x==2 && y==1)
			ans[l]=(res1+res4)%mod,ans[r]=res4;
		if(x==2 && y==0)
			ans[l]=(res1+res4)%mod,ans[r]=0;
		if(x==1 && y==1)
			ans[l]=esp*res4%mod,ans[r]=esp*res4%mod;
		if(x==1 && y==0)
			ans[l]=res3,ans[r]=0;
		if(x==0 && y==0)
			ans[l]=0,ans[r]=0;
		if(op)
			swap(ans[l],ans[r]); 
      //其实只有两个需要乘q，就是两个人种类一样
	}
	for(int i=1;i<=2*n;i++)
		cout<<ans[i]<<" ";
}

```
看到这里，就点个赞吧。

---

### 题解 9：AT abc463 F - Senshuraku 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2026-06-21 12:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4n0moa6o

挺考验基本功的一道题。

令 $k=\max_{1\le i\le 2N}a_i$，最大值可能为 $k$ 或者 $k+1$。根据这两种情况分类讨论。

当最大值为 $k+1$ 时，必然是某些 $a_i=k$ 赢了成为 $k+1$。经过讨论每组两个数 $(x,y),x\lt y$ 的大小情况，我们得到如下几个种类：

::::info[$\max=k+1$ 的情况]

1.$x=y=k$，随机选一个都会贡献一个最大值 $k+1$；

2.$x\lt k,y=k$，选 $y$ 才会提供最大值 $k+1$，否则不提供最大值；

3.$y<k$，不会提供最大值 $k+1$。

::::

然后我们接下来分别枚举 $a_i$ 为最大值的时候。由于概率与最大值数量有关，所以我们需要知道最大值的数量。我们发现，对于除了 $a_i$ 所在组以外的组别，其是否提供最大值以及提供最大值的数量只与上文叙述组别种类有关。对于第 1 种最大值必然贡献 $1$；第 2 种根据提供最大值的数量，提供类似一个组合数状物的贡献；第 3 种最大值必然贡献 $0$。这里第 2 种的贡献数量是不确定的，假设贡献了 $i$ 个最大值，则最大值数量为 $sum_1+i$ 。对于 $i$ 的系数是组合数，所以预处理组合数 + 枚举数量可以 $\Theta(n)$ 算出。

当最大值为 $k$ 时，所有 $a_i=k$ 全输了，可能会有部分 $a_i=k-1$ 赢了成为 $k$。同样进行分类：

::::info[$\max=k$ 的情况]

1.$x=y=k$，只要存在这样的组别就不可能实现，因为无论谁赢都会使最大值变成 $k+1$；

2.$x=k-1,y=k$，必须选 $x$ 才会提供**两个**最大值 $k$；

3.$x<k-1,y=k$，必须选 $x$ 才会提供一个最大值 $k$；

4.$x=y=k-1$，随机选一个都会贡献一个最大值 $k$；

5.$x\lt k-1,y=k-1$，必须选 $y$ 才会提供一个最大值 $k$，否则不提供最大值；

6.$y\lt k-1$，不会提供最大值 $k+1$。

::::

存在组别 1，那么无解。发现对于第 5 种是自由元，其他的贡献固定，所以可以类似处理 $k+1$ 的情况，假设贡献了 $i$ 个最大值，则最大值数量为 $2sum_2+sum_3+sum_4+i$ 。同理预处理组合数 + 枚举数量。

那么此时我们的算法是 $\Theta(n^2)$ 的。注意到剩下的组的贡献仅与剩下组的各个种类数量相关，等同于 $a_i$ 当前所在组种类相关，所以实际上可以存下当 $a_i$ 当前种类不同时的答案，相同直接 $\Theta(1)$ 引用，无需 $\Theta(n)$ 做。可以优化到 $\Theta(n)$。

接下来大家自行推导吧，就不给出具体系数和代码了。自己推导挺好的。

---

### 题解 10：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-06-22 14:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m3rmeoxh

# AT_abc463_f 题解

这个题有点毒瘤，但是赛时一发过。

## 思路

记 $mx=\max\limits_{i=1}^{2N} a_i$，那么有个很显然的事实：满足 $a_i \in \{mx,mx-1\}$ 的所有 $i$ 才有可能成为冠军。所以对于 $a_i \notin \{mx,mx-1\}$ 的所有 $i$，直接输出 $0$ 即可。

我们先做以下规定：

- 用 $mxmx$ 表示出现 $mx,mx$ 的轮数，也就是说最大值对打最大值。
- 用 $mxsmx$ 表示出现 $mx,mx-1$ 的轮数，也就是最大值对打次大值，这里顺序不重要。
- 用 $mxx$ 表示出现 $mx$ 对打 $<mx-1$ 的轮数。
- 同理我们还可以表示 $smxsmx,smxx$。

首先求出上述这些量的值。

接下来枚举每个 $i$ 判断其成为冠军的概率时，先将他所在的这一轮从上述变量中减去。

接下来我们考虑 $a_i=mx-1$，枚举每一个符合该条件的 $i$，只要 $mxmx$ 不为零，那么战后必定出现一个 $mx+1$，这时 $a_i=mx-1$ 是不可能当冠军的，直接输出 $0$，否则呢，他只有赢了最后这一轮，才能参与冠军的竞争，那么当前概率为 $P=\frac{1}{2}$。对于 $mxsmx$，我们必须让 $mx-1$ 的一方赢，概率 $\times \frac{1}{2}$，此时产生 $2$ 个冠军竞争对手。对于 $mxx$，我们必须让 $<mx-1$ 的一方赢，概率 $times \frac{1}{2}$，此时产生 $1$ 个竞争对手。对于 $smxsmx$，任意一方赢都一样，添加 $1$ 个竞争对手。对于 $smxx$，有 $\frac{1}{2}$ 的概率增加 $1$ 个竞争对手，也有 $\frac{1}{2}$ 的概率不增加竞争对手。

那么现在有 $cnt=1+mxsmx \times 2 + mxx + smxsmx$ 个已确定的竞争对手，有 $P=\frac{1}{2^{mxsmx+mxx+1}}$ 的概率能够参与最后的竞争。接下来考虑当前 $i$ 所在的这一轮，如果对手是 $mx$ 那么肯定增加一个竞争对手，否则不增加。

但仍需进行 $smxx$ 次决策，每次等概率加上 $0$ 或 $1$ 个竞争对手。我们记这类决策 $k$ 次后，产生了新竞争对手之后，成为冠军的概率的期望为 $f(c,k)$，其中 $c$ 是已经确定的竞争对手，即 $cnt$。

推导得：

$$
f(c,k) = \frac{\sum\limits_{i=0}^k \frac{\binom{k}{i}}{c+i}}{2^k}
$$

最后输出 $f(cnt,smxx) \times P$ 即可。

这里简单解释一下，我们枚举 $i$ 表示恰好 $i$ 次决策选中了 $+1$ 的一方，那么 $k$ 个中要选出 $i$ 个即为 $\binom{k}{i}$，然后出现这种情况时，最终成为冠军的概率为 $\frac{1}{c+i}$，决策总共有 $2^k$ 个结果，因此最后 $\times \frac{1}{2^k}$。

同理，接下来推导 $a_i = mx$ 的情况。如果他输了，那么情况就跟刚刚求 $a_i=mx-1$ 的一样了，依旧不能出现 $mxmx$，并且自己这一轮的对手也不能是 $mx$。如果赢了，那么所有 $mxmx$ 都会产生 $1$ 个竞争对手，$mxsmx$ 等概率 $+1$ 或不增，$mxx$ 和 $mxsmx$ 同理，$smxsmx$ 和 $smxx$ 不改变竞争对手数量，因此 $P=\frac{1}{2}$，$cnt=1+mxmx$，最后得出 $f(cnt,mxsmx+mxx) \times P$，加上输的那部分输出即可。

## 代码

```cpp
using namespace IO;
using namespace Math;

int n;
int a[N],b[N];
int mxmx,mxsmx,mxx,smxsmx,smxx,xx;
map<pii,int> mp;

inline int calc(int c,int k) {
    if (mp.count(pii{c,k})) return mp[pii{c,k}];
    int ans=0;
    _rep(i,0,k) ans=(ans+C(k,i)*inverse(c+i))%mod;
    ans=ans*inverse(ksm(2,k))%mod;
    return mp[pii{c,k}]=ans;
}

i32 main() {
    Math::init_fact();
    read(n);
    _rep(i,1,n) read(a[i],b[i]);
    int mx=0;
    _rep(i,1,n) chmax(mx,max(a[i],b[i]));
    _rep(i,1,n) {
        int c=a[i],d=b[i];
        if (c<d) swap(c,d);
        if (c==mx) {
            if (d==mx) mxmx++;
            else if (d==mx-1) mxsmx++;
            else mxx++;
        } else if (c==mx-1) {
            if (d==mx-1) smxsmx++;
            else smxx++;
        } else xx++;
    }
    _rep(i,1,n) {
        // cout<<"test: "<<i*2-1<<" ";
        int c=a[i],d=b[i];
        if (c<d) swap(c,d);
        if (c==mx) {
            if (d==mx) mxmx--;
            else if (d==mx-1) mxsmx--;
            else mxx--;
        } else if (c==mx-1) {
            if (d==mx-1) smxsmx--;
            else smxx--;
        } else xx--;
        if (a[i]<mx-1) writesp(0);
        else {
            if (a[i]==mx) {
                int ans1=0;
                if (mxmx==0 && b[i]!=mx) {
                    int p=inverse(ksm(2,mxsmx+mxx));
                    int cnt=1+mxsmx*2+mxx+smxsmx;
                    if (b[i]==mx-1) cnt++,p=p*inverse(2)%mod;
                    else p=p*inverse(2)%mod;
                    ans1=calc(cnt,smxx)*p%mod;
                }
                int p=inverse(2);
                int cnt=1+mxmx;
                int ans2=calc(cnt,mxsmx+mxx)*p%mod;
                int res=(ans1+ans2)%mod;
                writesp(res);
            } else {
                if (mxmx) writesp(0);
                else {
                    int p=inverse(ksm(2,mxsmx+mxx));
                    int cnt=1+mxsmx*2+mxx+smxsmx;
                    if (b[i]==mx) cnt++,p=p*inverse(2)%mod;
                    else if (b[i]==mx-1) p=p*inverse(2)%mod;
                    else p=p*inverse(2)%mod;
                    int res=calc(cnt,smxx)*p%mod;
                    writesp(res);
                }
            }
        }
        // cout<<endl;
        // cout<<"test: "<<i*2<<" ";
        if (b[i]<mx-1) writesp(0);
        else {
            if (b[i]==mx) {
                int ans1=0;
                if (mxmx==0 && a[i]!=mx) {
                    int p=inverse(ksm(2,mxsmx+mxx));
                    int cnt=1+mxsmx*2+mxx+smxsmx;
                    if (a[i]==mx-1) cnt++,p=p*inverse(2)%mod;
                    else p=p*inverse(2)%mod;
                    ans1=calc(cnt,smxx)*p%mod;
                }
                int p=inverse(2);
                int cnt=1+mxmx;
                int ans2=calc(cnt,mxsmx+mxx)*p%mod;
                int res=(ans1+ans2)%mod;
                writesp(res);
                // cout<<"no 96: "<<ans1*96%mod<<" "<<ans2*96%mod<<" "<<res*96%mod<<endl;
            } else {
                if (mxmx) writesp(0);
                else {
                    int p=inverse(ksm(2,mxsmx+mxx));
                    int cnt=1+mxsmx*2+mxx+smxsmx;
                    if (a[i]==mx) cnt++,p=p*inverse(2)%mod;
                    else if (a[i]==mx-1) p=p*inverse(2)%mod;
                    else p=p*inverse(2)%mod;
                    int res=calc(cnt,smxx)*p%mod;
                    writesp(res);
                }
            }
        }
        c=a[i],d=b[i];
        if (c<d) swap(c,d);
        if (c==mx) {
            if (d==mx) mxmx++;
            else if (d==mx-1) mxsmx++;
            else mxx++;
        } else if (c==mx-1) {
            if (d==mx-1) smxsmx++;
            else smxx++;
        } else xx++;
        // cout<<endl;
    }
}
```

---

### 题解 11：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：reinforest（UID 814556）
- 发布时间：2026-06-22 18:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8wz77io1

这道题放在 abc 真的体验不好。虽然是蓝题但是真的是一堆细节在赛场上真的很难切掉就是了。

设原序列中最大值为 $m$，可以统计出以下 $5$ 种二元组的个数：

1. $(m,m)$，记为 $cnt_1$，记此时 $m$ 能够最终胜出的概率为 $res_1$；
2. $(m,m-1)$，记为 $cnt_2$，记此时 $m$ 能够最终胜出的概率为 $resmx_2$，此时 $m-1$ 能够最终胜出的概率为 $resmn_2$；
3. $(m,k)(k<m-1)$，记为 $cnt_3$，记此时 $m$ 能够最终胜出的概率为 $res_3$；
4. $(m-1,m-1)$，记为 $cnt_4$，记此时 $m-1$ 能够最终胜出的概率为 $res_4$；
5. $(m-1,k)(k<m-1)$，记为 $cnt_5$，记此时 $m-1$ 能够最终胜出的概率为 $res_5$。

不难发现其余的二元组对答案都无关紧要，可以直接删除。最后在输出的时候直接对于这些无关紧要的二元组输出 $0$ 即可。

不难发现 $cnt_4$ 以及 $cnt_1$ 这些二元组而言，比赛结束之后这些二元组的方式也已经确定了。所以有效的比赛只有 $2^{cnt_2+cnt_3+cnt_5}$ 种。

然后考虑计数。能赢的概率无外乎就是如下的计算方法：$\frac{\sum_i\text{成为最大值，且最大值个数为} i \text{的方案数}}{总共的方案数}\times \frac{1}{i}$，其中 $1/i$ 表示这个人成为最大值之后能够获胜的概率。

不难发现如果 $cnt_1 > 0$ 的时候最大值就一定是 $m+1$ 了，所以我们分两种情况：

#### 最大值为 $m$

此时要求 $cnt_1=0$。

首先，**$cnt_2$ 中必须 $m-1$ 胜出，$cnt_3$ 中必须 $k$ 胜出**，这样就一定有至少 $2cnt_2+cnt_3+cnt_4$ 个 $m$。

- 考虑**其中一个** $res_5$ 的计数，注意我们相当于已经取走了一个数，考虑枚举剩余的 $cnt_5-1$ 中 $m-1$ 胜出的个数 $i$：

$$
res_5=\frac{1}{2^{cnt_2+cnt_3+cnt_5}}\sum\limits_{i=0}^{cnt_5-1} \binom{cnt_5-1}{i} \frac{1}{2cnt_2+cnt_3+cnt_4+i+1}
$$

- 考虑 $res_4$ 的计数，由于不在有效的比赛内，所以想求其中一个数胜出的概率还需要乘以 $1/2$，同时，此时我们并没有在 $cnt_5$ 中取走任何
数，所以可以直接枚举：

$$
res_4=\frac{1}{2^{cnt_2+cnt_3+cnt_5+1}}\sum\limits_{i=0}^{cnt_5} \binom{cnt_5}{i} \frac{1}{2cnt_2+cnt_3+cnt_4+i}
$$

- 考虑 $resmn_2$ 的计数，与 $res_4$ 唯一的区别是 $resmn_2$ 在有效的比赛内的：

$$
resmn_2=\frac{1}{2^{cnt_2+cnt_3+cnt_5}}\sum\limits_{i=0}^{cnt_5} \binom{cnt_5}{i} \frac{1}{2cnt_2+cnt_3+cnt_4+i}
$$

- 考虑 $resmx_2,res_3$ 的计数，这些计数在最大值为 $m+1$ 的情况下仍有出现；该情况下，概率与 $resmn_2$ 相同。

#### 最大值为 $m+1$

此时对 $cnt$ 没有要求，并且没有对于一个二元组做出必须胜出的要求。

- 考虑 $cnt_1$ 的计数，此时我们需要枚举 $cnt_2,cnt_3$ 中有多少个 $m$ 变成 $m+1$；同样地，不在有效的比赛内，所以想求其中一个数胜出的概率还需要乘以 $1/2$；注意 $cnt_5$ 可以随便排：

$$
res_1=\frac{1}{2^{cnt_2+cnt_3+cnt_5+1}}\sum\limits_{i=0}^{cnt_2+cnt_3} \binom{cnt_2+cnt_3}{i} \frac{2^{cnt_5}}{cnt_1+i}
$$

- 考虑 $resmx_2,res_3$ 的计数，同样需要枚举 $cnt_2,cnt_3$ 中有多少个 $m$ 变成 $m+1$，注意我们相当于已经预先取走了一个二元组（钦定了一个二元组的最终状态），加上最大值为 $m$ 的情况：

$$
res_3=\frac{1}{2^{cnt_2+cnt_3+cnt_5}}\left(\sum_{i=0}^{cnt_2+cnt_3-1} \binom{cnt_2+cnt_3-1}{i} \frac{2^{cnt_5}}{i+1+cnt_1} + \sum\limits_{i=0}^{cnt_5} \binom{cnt_5}{i} \frac{1}{2cnt_2+cnt_3+cnt_4+i}\right)
$$

- 可以发现 $resmx_2$ 与 $res_3$ 相同。

预处理阶乘逆元，这些式子都可以在 $O(n)$ 或者 $O(n \log \bmod)$ 的时间复杂度内求出。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
constexpr ll N=4e5+5,modd=998244353;
ll a[N],n;
inline ll qpow(ll a,ll b=modd-2){
	ll ret=1;
	while(b){
		if(b&1)ret=(ret*a)%modd;
		a=(a*a)%modd;
		b>>=1;
	}
	return ret;
}
ll fac[N],inv[N];
inline void init(){
	fac[0]=1;
	for(ll i=1;i<N;i++){
		fac[i]=(fac[i-1]*i)%modd;
	}
	inv[N-1]=qpow(fac[N-1],modd-2);
	for(ll i=N-2;i>=0;i--){
		inv[i]=(inv[i+1]*(i+1))%modd;
	}
}
inline ll C(ll n,ll m){
	if(n<m)return 0;
	if(m==0)return 1;
	return fac[n]*inv[m]%modd*inv[n-m]%modd;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	init(); 
	cin>>n;
	for(int i=1;i<=2*n;i++){
		cin>>a[i];
	}
	ll mx=0,cnt1=0,cnt2=0,cnt3=0,cnt4=0,cnt5=0;
	for(int i=1;i<=2*n;i++){
		mx=max(mx,a[i]);
	}
	for(int i=1;i<=n;i++){
		if(a[i*2]==mx && a[i*2-1]==mx){
			cnt1++;
			continue;
		}
		if(a[i*2]==mx || a[i*2-1]==mx){
			if(a[i*2]==mx-1 || a[i*2-1]==mx-1){
				cnt2++;
				continue;
			}
			cnt3++;
			continue;
		}
		if(a[i*2]==mx-1 && a[i*2-1]==mx-1){
			cnt4++;
			continue;
		}
		if(a[i*2]==mx-1 || a[i*2-1]==mx-1){
			cnt5++;
			continue;
		}
	}
	ll res1=0,res2mx=0,res2mn=0,res3=0,res4=0,res5=0;
	if(cnt1==0){
		//给 cnt5 的 mx-1 计数 
		for(int i=0;i<=cnt5-1;i++){
			res5=(res5+C(cnt5-1,i)*qpow(i+1+2*cnt2+cnt3+cnt4)%modd)%modd;
		}
		res5=(res5*qpow((modd+1)/2,cnt2+cnt3+cnt5))%modd;
		//给 cnt2,cnt4 的 mx-1 计数
		for(int i=0;i<=cnt5;i++){
			res4=(res4+C(cnt5,i)*qpow(i+2*cnt2+cnt3+cnt4)%modd)%modd;
		}
		res2mn=res2mx=res3=res4; //给 cnt3,cnt2 的 mx 计数
		res4=(res4*qpow((modd+1)/2,cnt2+cnt3+cnt5+1))%modd;	
		res2mn=(res2mn*qpow((modd+1)/2,cnt2+cnt3+cnt5))%modd;
	}
	//给 cnt1 的 mx 计数
	for(int i=0;i<=cnt2+cnt3;i++){
		res1=(res1+C(cnt2+cnt3,i)*qpow(i+cnt1)%modd*qpow(2,cnt5)%modd)%modd;
	} 
	//给 cnt2、cnt3 的 mx 计数
	for(int i=0;i<=cnt2+cnt3-1;i++){
		res2mx=(res2mx+C(cnt2+cnt3-1,i)*qpow(i+1+cnt1)%modd*qpow(2,cnt5)%modd)%modd;
		res3=(res3+C(cnt2+cnt3-1,i)*qpow(i+1+cnt1)%modd*qpow(2,cnt5)%modd)%modd;
	} 	
	res1=(res1*qpow((modd+1)/2,cnt2+cnt3+cnt5+1))%modd;
	res2mx=(res2mx*qpow((modd+1)/2,cnt2+cnt3+cnt5))%modd;
	res3=(res3*qpow((modd+1)/2,cnt2+cnt3+cnt5))%modd;
	for(int i=1;i<=n;i++){
		if(a[i*2]==mx && a[i*2-1]==mx){
			cout<<(res1%modd+modd)%modd<<" "<<(res1%modd+modd)%modd<<" ";
			continue;
		}
		if(a[i*2]==mx || a[i*2-1]==mx){
			if(a[i*2-1]==mx-1){
				cout<<(res2mn%modd+modd)%modd<<" "<<(res2mx%modd+modd)%modd<<" ";
			}else if(a[i*2]==mx-1){
				cout<<(res2mx%modd+modd)%modd<<" "<<(res2mn%modd+modd)%modd<<" ";
			}else if(a[i*2-1]==mx){
				cout<<(res3%modd+modd)%modd<<" 0 ";
			}else{
				cout<<"0 "<<(res3%modd+modd)%modd<<" ";
			}
			continue;
		}
		if(a[i*2]==mx-1 && a[i*2-1]==mx-1){
			cout<<(res4%modd+modd)%modd<<" "<<(res4%modd+modd)%modd<<" ";
			continue;
		}
		if(a[i*2]==mx-1 || a[i*2-1]==mx-1){
			if(a[i*2-1]==mx-1){
				cout<<(res5%modd+modd)%modd<<" 0 ";
			}else{
				cout<<"0 "<<(res5%modd+modd)%modd<<" ";
			}
			continue;
		}
		cout<<"0 0 ";
	}	
	return 0;
}
```

---

### 题解 12：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：my_dream666（UID 1636464）
- 发布时间：2026-06-22 14:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rrqb9qxb

## 前言

[洛谷题目传送门](https://www.luogu.com.cn/problem/AT_abc463_f)。

[AtCoder 题目传送门](https://atcoder.jp/contests/abc463/tasks/abc463_f)。

这题就是个分类讨论，但是巨石。

## 题意简述

有 $2n$ 个人，还需要打 $n$ 场比赛，其中第 $i$ 和 $i+1$ 个人打，它们之前各赢了 $a_i$ 场比赛。

打完这 $n$ 场比赛后，冠军从赢的比赛最多的人中等概率选取。求出每个人能成为冠军的概率。

## 做法

令 $maxn=\max_{i=1}^n a_i$，容易发现 $a_i\le maxn-2$ 的人都不可能成为冠军，因为即使它赢了也不能到达 $maxn$，所以可以把这样的 $a_i$ 设为 $-2$。

那么这样一共有 $5$ 种搭配：

- $(maxn,maxn)$。
- $(maxn,maxn-1)$。
- $(maxn,-2)$。
- $(maxn-1,maxn-1)$。
- $(maxn-1,-2)$。

依次编号为 $0\sim 4$，令 $cnt_{i}$ 为第 $i$ 种的搭配数，$b_i$ 为 $i$ 所在的搭配种类。

接下来分类讨论：

1. $a_i=maxn$。
   
   - $cnt_0\neq 0$。
     
     由于第 $0$ 种的存在，$n$ 场比赛后必有人赢了 $maxn+1$ 场，所以 $i$ 必赢才行。
     
     - $b_i=0$，令 $cnt_1+cnt_2=s$。
       
       $$
       ans_i=\frac{1}{2}\sum_{i=0}^{s}\frac{\binom{i}{s}}{2^{s}
       \times (i+cnt_0)}
       $$

       $\frac{\binom{i}{s}}{2^{s}}$ 是出现这种情况的概率，$\frac{1}{i+cnt_0}$ 从 $i+cnt_0$ 个中选出 $i$ 作为冠军的概率，$1/2$ 是乘上它赢的概率，下面的式子含义类似。

     - $b_i\neq 0$，那么第 $1,2$ 种有一个已经确定，稍微调整一下。
       
       $$
       ans_i=\sum_{i=0}^{s-1}\frac{\binom{i}{s-1}}{2^{s}
       \times (i+cnt_0+1)}
       $$

       没乘 $1/2$ 是因为已经固定了，下面类似。

   - $cnt_0=0$，意味着 $b_i\neq 0$，分两种情况相加。
     
     - 如果 $i$ 赢了，和上面的一样。
       
       $$
       ans_i=\sum_{i=0}^{s-1}\frac{\binom{i}{s-1}}{2^{s}
       \times (i+cnt_0+1)}
       $$

     - 如果 $i$ 输了，就不能有 $maxn$ 赢了。所以第 $1,2$ 种的方案是确定的，$3$ 不影响，只需要讨论 $4$。
       
       $$
       ans_i=\sum_{i=0}^{cnt_4}\frac{\binom{i}{cnt_4}}{2^{s+cnt_4}\times (2cnt_1+cnt_2+cnt_3+i)}
       $$

2. $a_i=maxn-1$，易知 $cnt_0=0$ 才行。又由于 $maxn$ 一定存在，所以 $i$ 必赢，$maxn$ 必不赢。
   -  $b_i=1$，和上面一样。
      
      $$
      ans_i=\sum_{i=0}^{cnt_4}\frac{\binom{i}{cnt_4}}{2^{s+cnt_4}\times (2cnt_1+cnt_2+cnt_3+i)}
      $$

   -  $b_i=3$，和上面的区别就是需要乘上 $1/2$，即它赢的概率。
      
      $$
      ans_i=\frac{1}{2}\sum_{i=0}^{cnt_4}\frac{\binom{i}{cnt_4}}{2^{s+cnt_4}\times (2cnt_1+cnt_2+cnt_3+i)}
      $$

   -  $b_i=4$，区别还是有一个已经确定，细微调整。
      
      $$
      ans_i=\sum_{i=0}^{cnt_4-1}\frac{\binom{i}{cnt_4-1}}{2^{s+cnt_4}\times (2cnt_1+cnt_2+cnt_3+i+1)}
      $$

终于分类讨论完了，完结散花，时间复杂度为 $\mathcal O(n)$。

:::info[code]

```cpp
#include<cstdio>
#include<algorithm>
using namespace std;
const int N=2e5+10;
const int M=4e5+10;
const int mod=998244353;

int a[M],cnt[5],b[M],ans[M];
int inv[N],Inv[M],factorial[N],INV[N];
int f[N],sum1,g[N],sum2,h[N],sum3,k[N],sum4;

void read(){}

template <typename T,typename ...Args>
void read(T &x,Args &...args)
{
    x=0;
    char ch=getchar();
    while(ch<'0'||ch>'9') ch=getchar();
    while(ch>='0'&&ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    read(args...);
}

int quick(int x)
{
    int b=mod-2,ans=1;
    while(b)
    {
        if(b&1) ans=1ll*ans*x%mod;
        x=1ll*x*x%mod;
        b>>=1;
    }
    return ans;
}

inline void MOD(int &x)
{
    if(x>=mod) x-=mod;
}

inline int C(int x,int y)
{
    return 1ll*factorial[x]*INV[y]%mod*INV[x-y]%mod;
}

void init(int n,int m)
{
    inv[0]=1;  inv[1]=quick(2);
    for(int i=2;i<=n;i++) inv[i]=1ll*inv[i-1]*inv[1]%mod;
    Inv[1]=1;
    for(int i=2;i<=m;i++) Inv[i]=mod-1ll*(mod/i)*Inv[mod%i]%mod;
    factorial[0]=1;
    for(int i=1;i<=n;i++) factorial[i]=1ll*factorial[i-1]*i%mod;
    INV[n]=quick(factorial[n]);
    for(int i=n;i>=1;i--) INV[i-1]=1ll*INV[i]*i%mod;

    for(int i=0;i<=cnt[1]+cnt[2];i++)
    {
        f[i]=1ll*C(cnt[1]+cnt[2],i)*inv[cnt[1]+cnt[2]]%mod;
        sum1=(1ll*f[i]*Inv[i+cnt[0]]+sum1)%mod;
    }
    for(int i=0;i<cnt[1]+cnt[2];i++)
    {
        g[i]=1ll*C(cnt[1]+cnt[2]-1,i)*inv[cnt[1]+cnt[2]]%mod;
        sum2=(1ll*g[i]*Inv[i+cnt[0]+1]+sum2)%mod;
    }
    for(int i=0;i<=cnt[4];i++)
    {
        h[i]=1ll*C(cnt[4],i)*inv[cnt[1]+cnt[2]+cnt[4]]%mod;
        sum3=(1ll*h[i]*Inv[(cnt[1]<<1)+cnt[2]+cnt[3]+i]+sum3)%mod;
    }
    for(int i=0;i<cnt[4];i++)
    {
        k[i]=1ll*C(cnt[4]-1,i)*inv[cnt[1]+cnt[2]+cnt[4]]%mod;
        sum4=(1ll*k[i]*Inv[(cnt[1]<<1)+cnt[2]+cnt[3]+i+1]+sum4)%mod;
    }
}

int main()
{
    int n,m,x;
    read(n);  m=n<<1;
    for(int i=1;i<=m;i++) read(a[i]);
    int maxn=*max_element(a+1,a+1+m);
    for(int i=1;i<=m;i++) if(a[i]<maxn-1) a[i]=-2;
    for(int i=1;i<=m;i+=2)
    {
        if(a[i]==maxn&&a[i+1]==maxn) x=0;
        else if(a[i]==maxn||a[i+1]==maxn)
        {
            if(a[i]==maxn-1||a[i+1]==maxn-1) x=1;
            else x=2;
        }
        else if(a[i]==maxn-1&&a[i+1]==maxn-1) x=3;
        else if(a[i]==maxn-1||a[i+1]==maxn-1) x=4;
        else continue;
        b[i]=b[i+1]=x;  cnt[x]++;
    }
    init(n,m);
    for(int i=1;i<=m;i++)
    {
        if(a[i]==-2) continue;
        if(a[i]==maxn)
        {
            if(cnt[0])
            {
                if(!b[i]) ans[i]=1ll*inv[1]*sum1%mod;
                else ans[i]=sum2;
            }
            else
            {
                ans[i]=sum2+sum3;
                if(ans[i]>=mod) ans[i]-=mod;
            }
        }
        else
        {
            if(!cnt[0])
            {
                if(b[i]!=4)
                {
                    if(b[i]==3) ans[i]=1ll*inv[1]*sum3%mod;
                    else ans[i]=sum3;
                }
                else ans[i]=sum4;
            }
        }
    }
    for(int i=1;i<=m;i++) printf("%d ",ans[i]);
    return 0;
}

/*
g++ 1643.cpp -o 1643 -O2 -Wall -std=c++14
*/
```
:::

---

### 题解 13：题解：AT_abc463_f [ABC463F] Senshuraku

- 作者：wenhaoran11（UID 1461518）
- 发布时间：2026-06-22 10:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hmndvxl

## 题意
有 $n$ 场比赛，每场比赛有两个人参加，每个人有 $\frac{1}{2}$ 的概率获胜，但不会同时获胜。你知道了每个人在比赛之前的获胜次数。系统会在最后获胜场数最多的人中等概率的选取一个作为冠军，问你对于每一个 $i$，求他的获胜概率。
## 题解
假设在第 $n$ 场比赛之前，获胜最多的场数为 $w$，那么冠军胜场数只可能是 $w$ 或者 $w+1$，所以我们分别考虑这两种情况，然后相加。

只用 $w-1$ 和 $w$ 可以让胜场数加一，所以我们只考虑这两种情况。我们 $m_i$ 分别表示以下情况。
|$m_0$|$w,w$    |
|:---:|:-------:|
|$m_1$|$w,w-1$  |
|$m_2$|$w,0$    |
|$m_3$|$w-1,w-1$|
|$m_4$|$w-1,0$  |
|$m_5$|$0,0$    |

其中 $0$ 表示无论怎样都不会改变，没有作用。

我们先考虑 $w+1$ 作为最后答案的情况，考虑每一个 $m$ 可能的贡献。
|$m=0$|$1$       |
|:---:|:--------:|
|$m=1$|$\frac{1}{2}$|
|$m=2$|$\frac{1}{2}$|
|$m=3$|$0$       |
|$m=4$|$0$       |
|$m=5$|$0$       |

表格后面的数值表示出现的概率，这个很好想的，就是看有没有可能出现 $w+1$。

其中 $ k = m_0$ 是一定会有贡献的了，而 $x = m_1 + m_2$ 是有可能出贡献的，然后设 $t$ 表示在 $x$ 场中选择的场数，这个可以枚举，式子为 $\frac{\binom{x}{t}}{2^{x}}$。

然后考虑对于每个选手成为冠军的的可能性，如果他是 $k$ 里面的，就必须赢，要除以二，最后还要除以 $w$，是选到他的概率。为 $\frac{1}{2} \times \frac{\binom{x}{t}}{2^{x}} \times \frac{1}{w} = \frac{\binom{x}{t}}{2^{x+1} \times w}$。

如果他是 $x$ 里面的，他也必须赢，要除以二，他还要在 $x-1$ 场比赛里选 $t-1$ 个人，所以是 $\frac{1}{2} \times \frac{\binom{x-1}{y-1}}{2^{x-1}} = \frac{\binom{x-1}{y-1}}{2^{x}}$。

这就是 $w+1$ 作为最后胜场数的概率了，$w$ 作为胜场数是非常像的，就不讲了，看下代码就知道了。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=4e5+5,mod=998244353;
int n,mx=LLONG_MIN,l[N],r[N],m[N],fac[N],inv[N];
struct node{
	int p1,p2;
};
node p[N];
int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=(res*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return res;
}
int f(int a,int b){
	if(a>b) swap(a,b);
	if(b==mx){
		if(a==mx) return 0;
		if(a+1==mx) return 1;
		return 2;
	}
	if(b+1==mx){
		if(a+1==mx) return 3;
		return 4; 
	}
	return 5;
}
int C(int n,int m){
	if(n<0||m<0||n<m) return ~(-1);
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
	scanf("%lld",&n);
	for(int i=1;i<=n;i++){
		scanf("%lld%lld",&l[i],&r[i]);
		mx=max(mx,max(l[i],r[i]));
	}
	for(int i=1;i<=n;i++){
		int x=f(l[i],r[i]);
		m[x]++;
	}
	fac[0]=1;
	for(int i=1;i<=N-2;i++){
		fac[i]=(fac[i-1]*i)%mod;
	}
	inv[N-2]=qpow(fac[N-2],mod-2);
	for(int i=N-3;i>=0;i--){
		inv[i]=(inv[i+1]*(i+1))%mod;
	}
	int x=m[1]+m[2],k=m[0];
	if(k>0){
		for(int w=k;w<=x+k;w++){
			int val=C(x,w-k)%mod*qpow(qpow(2,x),mod-2)%mod*qpow(w,mod-2)%mod;
			p[0].p1=(p[0].p1+val*qpow(2,mod-2)%mod)%mod;
			p[0].p2=p[0].p1; 
		}
	}
	for(int w=k+1;w<=x+k;w++){
		int val=C(x-1,w-k-1)%mod*qpow(qpow(2,x),mod-2)%mod*qpow(w,mod-2)%mod;
	    p[1].p1=(p[1].p1+val)%mod;
		p[2].p1=(p[2].p1+val)%mod;
	}
	if(m[0]==0){
		int x=m[4],k=2*m[1]+m[2]+m[3];
		for(int w=k;w<=x+k;w++){
			int val=C(x,w-k)%mod*qpow(qpow(2,m[1]+m[2]+m[4]),mod-2)%mod*qpow(w,mod-2)%mod;
			p[1].p1=(p[1].p1+val)%mod;
			p[1].p2=(p[1].p2+val)%mod;
			p[2].p1=(p[2].p1+val)%mod;
			p[3].p1=(p[3].p1+val*qpow(2,mod-2)%mod)%mod;
			p[3].p2=p[3].p1;			
		}
		for(int w=k+1;w<=x+k;w++){
			int val=C(x-1,w-k-1)%mod*qpow(qpow(2,m[1]+m[2]+m[4]),mod-2)%mod*qpow(w,mod-2)%mod;
			p[4].p1=(p[4].p1+val)%mod; 
		}
	}
	for(int i=1;i<=n;i++){
		int x=f(l[i],r[i]);
		if(l[i]<r[i]){
			cout<<p[x].p2<<' '<<p[x].p1<<' ';
		}else{
			cout<<p[x].p1<<' '<<p[x].p2<<' ';
		}
	}
	return ~(-1);
}
```

---

